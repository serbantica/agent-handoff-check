import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

SCRIPT = pathlib.Path(__file__).parent.parent / "skills/check-agent-data/scripts/check.py"
spec = importlib.util.spec_from_file_location("check", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

FILLER = "This paragraph only makes the document long enough to count as a whole page of documentation for a reader. " * 5
DOC = FILLER + "\nAll of these requests count towards your personal rate limit of **5,000 requests per hour**.\nSearch allows up to 30 requests per minute.\n"


@pytest.fixture
def src(tmp_path):
    f = tmp_path / "doc.md"
    f.write_text(DOC, encoding="utf-8")
    meta = check.save(str(f), tmp_path / "s")
    return str(f), tmp_path / "s", meta


def one(src, level="strict", **c):
    claim = {"claim": "The limit is 5,000 requests per hour", "source": src[0], "verdict": "confirmed", "quote": "your personal rate limit of 5,000 requests per hour"} | c
    r = check.judge([claim], check.load_sources(src[1]), level)
    return r["claims"][0]["verdict"], r["decision"]


def test_real_quote_passes(src):
    assert src[2]["complete"]
    assert one(src) == ("confirmed", "pass")


@pytest.mark.parametrize("quote", [None, "", "the limit", "your personal rate limit of 9,000 requests per hour"])
def test_no_confirmed_without_a_quote_that_is_in_the_source(src, quote):
    assert one(src, quote=quote) == ("not_verifiable", "stop")


def test_number_must_be_in_the_quote(src):
    assert one(src, claim="The limit is 5,000 per hour and 30 per minute for search")[0] == "partly"


def test_typography_does_not_matter(src):
    assert one(src, quote="Your personal  rate limit of `5,000 requests per hour`")[0] == "confirmed"


@pytest.mark.parametrize("level,stopping", [("relaxed", {"contradicted"}), ("balanced", {"contradicted", "not_found"}),
                                            ("strict", {"contradicted", "not_found", "partly", "not_verifiable"})])
def test_levels_change_the_decision_and_not_the_verdict(src, level, stopping):
    for v in check.VERDICTS:
        got, decision = one(src, level, verdict=v)
        assert got == v
        assert decision == ("stop" if v in stopping else "pass")


def test_changed_or_missing_source(src):
    (src[1] / f"{src[2]['id']}.txt").write_text(DOC + "The limit is 9 per day.")
    assert one(src)[0] == "not_verifiable"
    assert one(src, source="never-saved.md")[0] == "not_verifiable"


def test_unknown_verdict_and_empty_list_stop(src):
    assert one(src, "relaxed", verdict="fine")[0] == "not_verifiable"
    assert check.judge([], {}, "relaxed")["decision"] == "stop"


def test_command_line(src, tmp_path):
    f = tmp_path / "v.json"
    run = lambda: subprocess.run([sys.executable, SCRIPT, "judge", f, src[1]], capture_output=True, text=True).returncode
    f.write_text(json.dumps({"claims": [{"claim": "x", "source": src[0], "verdict": "confirmed", "quote": "your personal rate limit of 5,000 requests"}]}))
    assert run() == 0
    f.write_text(json.dumps({"claims": [{"claim": "x", "source": src[0], "verdict": "not_found"}]}))
    assert run() == 1
    f.write_text("not json")
    assert run() == 2


def test_a_bad_quote_does_not_hide_a_contradiction(src):
    assert one(src, "relaxed", verdict="contradicted", quote="not there at all, really") == ("contradicted", "stop")


def test_text_that_ends_in_the_middle_of_a_sentence_is_not_complete():
    assert check.completeness(FILLER + "\n\nThe first line of the paragraph is whole.\nThe second one stops")
    assert not check.completeness(FILLER + "\n\nSee also the page about limits.")


@pytest.fixture
def docs(tmp_path):
    d = tmp_path / "docs"
    (d / "a").mkdir(parents=True)
    (d / "a/limits.md").write_text("# Limits\n\nA hook can have up to 6 fallback addresses.\n")
    (d / "b.md").write_text("# Accounts\n\nHooks of a personal account can have only 2 fallback addresses.\n")
    (d / "c.bin").write_bytes(b"\0\1")
    assert check.save_folder(d, tmp_path / "s")["saved"] == 2
    return tmp_path / "s"


def test_a_set_is_confirmed_only_after_two_different_searches(docs):
    src = check.load_sources(docs)
    c = {"id": 1, "claim": "Up to 6 fallback addresses", "source": "a/limits.md", "verdict": "confirmed", "quote": "A hook can have up to 6 fallback addresses."}
    for words, want in ((None, "not_verifiable"), (["fallback address"], "not_verifiable"), (["fallback address", "fallback addresses"], "not_verifiable"), (["fallback address", "personal account hook"], "confirmed")):
        assert check.judge_claim(c, src, {"1": words} if words else None)[0] == want
    assert check.judge_claim({**c, "verdict": "partly"}, src)[0] == "partly"


def test_find_returns_the_exception_from_another_page_and_logs_the_search(docs):
    r = subprocess.run([sys.executable, SCRIPT, "find", docs, "1", "fallback addresses"], capture_output=True, text=True)
    found = json.loads(r.stdout)
    assert found["searched_sources"] == 2 and {p["source"] for p in found["passages"]} == {"a/limits.md", "b.md"}
    assert check.load_searches(docs) == {"1": ["fallback addresses"]}


def test_a_claim_can_join_two_pages(docs):
    src, searches = check.load_sources(docs), {"1": ["x one", "y two"]}
    c = {"id": 1, "claim": "6 fallback addresses, 2 for a personal account", "source": "a/limits.md", "verdict": "confirmed", "quote": "A hook can have up to 6 fallback addresses."}
    assert check.judge_claim(c, src, searches)[0] == "partly"
    assert check.judge_claim({**c, "source2": "b.md", "quote2": "Hooks of a personal account can have only 2 fallback addresses"}, src, searches)[0] == "confirmed"
    assert check.judge_claim({**c, "source2": "b.md", "quote2": "this text is not on that page"}, src, searches)[0] == "not_verifiable"
