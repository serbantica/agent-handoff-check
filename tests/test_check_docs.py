import importlib.util
import json
import pathlib
import subprocess
import sys

import pytest

SCRIPT = pathlib.Path(__file__).parent.parent / "experimental/check-agent-docs/scripts/check.py"
spec = importlib.util.spec_from_file_location("check_docs", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)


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
