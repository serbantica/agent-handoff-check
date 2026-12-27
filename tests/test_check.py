import http.server
import importlib.util
import json
import pathlib
import subprocess
import sys
import threading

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
    for level in check.STOPS:
        assert one(src, level, quote=quote) == ("unproven", "stop")
        assert one(src, level, quote=quote, verdict="partly") == ("unproven", "stop")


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
    for v in check.VERDICTS:
        assert one(src, "relaxed", verdict=v) == ("unproven", "stop")
        assert one(src, "relaxed", verdict=v, source="never-saved.md") == ("unproven", "stop")


def test_unknown_verdict_and_empty_list_stop(src):
    assert one(src, "relaxed", verdict="fine") == ("unproven", "stop")
    assert one(src, "relaxed", verdict="unproven") == ("unproven", "stop")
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


def test_a_source_read_in_part_is_a_doubt_and_an_invented_quote_from_it_is_not(tmp_path):
    f = tmp_path / "half.md"
    f.write_text(DOC + "\n[truncated]")
    s = str(f), tmp_path / "s", check.save(str(f), tmp_path / "s")
    assert one(s, "balanced") == ("not_verifiable", "pass")
    assert one(s, "balanced", quote="a limit that nobody has ever written down") == ("unproven", "stop")


@pytest.mark.parametrize("body,word", [(b"%PDF-1.7\n" + DOC.encode(), "PDF"), (b"PK\x03\x04\0\0" + DOC.encode(), "binary"),
                                       (("\u0103\u0219 " * 20 + DOC).encode("iso8859-16"), "encoding")])
def test_a_file_that_is_not_text_is_not_a_complete_source(tmp_path, body, word):
    f = tmp_path / "doc.md"
    f.write_bytes(body)
    meta = check.save(str(f), tmp_path / "s")
    assert not meta["complete"] and word in meta["problems"][0]
    assert one((str(f), tmp_path / "s", meta))[1] == "stop"


@pytest.mark.parametrize("body", [DOC.replace("\n", "\r\n").encode(), DOC.encode("utf-16"), DOC.encode("utf-8-sig")])
def test_windows_text_files_are_text(tmp_path, body):
    f = tmp_path / "doc.md"
    f.write_bytes(body)
    assert one((str(f), tmp_path / "s", check.save(str(f), tmp_path / "s"))) == ("confirmed", "pass")


class Page(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-Type", "application/pdf" if self.path == "/pdf" else "text/plain")
        self.end_headers()
        self.wfile.write(DOC.replace("\n", "\r\n").encode())

    def log_message(self, *a):
        pass


def test_pages_from_a_server(tmp_path):
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Page)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    web = f"http://127.0.0.1:{srv.server_port}"
    assert one((web + "/text", tmp_path, check.save(web + "/text", tmp_path))) == ("confirmed", "pass")
    assert "PDF" in check.save(web + "/pdf", tmp_path)["problems"][0]
    srv.shutdown()


def verify(folder, claims, level="relaxed"):
    (folder / "v.json").write_text(json.dumps({"claims": claims}))
    return subprocess.run([sys.executable, SCRIPT, "verify", "v.json", "--level", level], cwd=folder, capture_output=True, text=True)


def test_verify_reads_the_source_again_and_ignores_the_copy_of_the_agent(tmp_path):
    good = {"claim": "x", "source": "doc.md", "verdict": "confirmed", "quote": "your personal rate limit of 5,000 requests"}
    (tmp_path / "doc.md").write_text(DOC)
    assert verify(tmp_path, [good], "strict").returncode == 0
    # The agent saves a source with an invented sentence in it: its own copy agrees with it, the real source does not.
    invented = "there is no limit on search requests"
    fake = tmp_path / "agent"
    fake.mkdir()
    (fake / "doc.md").write_text(DOC + invented + ".")
    meta = check.save(str(fake / "doc.md"), fake / "s")
    assert one((str(fake / "doc.md"), fake / "s", meta), claim="x", quote=invented)[1] == "pass"
    assert verify(tmp_path, [good | {"quote": invented}]).returncode == 1


def test_verify_does_not_read_files_outside_the_folder(tmp_path):
    (tmp_path / "secret.md").write_text(DOC)
    inside = tmp_path / "repo"
    inside.mkdir()
    (inside / "link.md").symlink_to(tmp_path / "secret.md")
    for where in ("../secret.md", str(tmp_path / "secret.md"), "link.md"):
        r = verify(inside, [{"claim": "x", "source": where, "verdict": "confirmed", "quote": "your personal rate limit of 5,000 requests"}])
        assert r.returncode == 2 and "outside" in r.stderr


def test_verify_stops_when_no_source_is_named(tmp_path):
    assert verify(tmp_path, [{"claim": "x", "verdict": "confirmed"}]).returncode == 1
