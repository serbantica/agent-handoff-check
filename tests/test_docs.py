import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "skills/check-agent-data/scripts"))
import check  # noqa: E402

DOC = (ROOT / "docs/how-the-code-works.md").read_text(encoding="utf-8")


def test_the_code_shown_is_the_code_that_runs():
    code = (ROOT / "skills/check-agent-data/scripts/check.py").read_text(encoding="utf-8")
    shown = re.findall(r"```python\n(.*?)```", DOC, re.S)
    assert len(shown) == 5 and all(s in code for s in shown)


def test_the_example_does_what_the_text_says(tmp_path):
    quote = "You can make up to 500 requests per hour"
    page = tmp_path / "page.md"
    c = {"claim": "Up to 5,000 requests an hour", "source": str(page), "verdict": "confirmed", "quote": quote}
    for body, want, why in ((quote, "partly", "numbers not in the quote: 5000"), ("Nothing about limits", "unproven", "the quote is not in the source")):
        page.write_text("Some words about the service and its rules. " * 8 + body + ".\n")
        out = tmp_path / want
        check.save(str(page), out)
        src = check.load_sources(out)
        assert check.judge_claim(c, src) == (want, [why])
        assert check.judge([c], src, "strict")["decision"] == "stop"
        assert check.judge([c], src, "balanced")["decision"] == ("pass" if want == "partly" else "stop")
