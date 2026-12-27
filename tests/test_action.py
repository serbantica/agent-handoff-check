import pathlib
import sys

ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import action_summary  # noqa: E402


def test_the_summary_escapes_what_the_agent_wrote():
    row = {"stops": True, "claim": "<img src=x>\n\n# Title", "verdict": "unproven", "quote": None, "source": "a.md", "lowered_because": ["no quote"], "missing": None}
    out = action_summary.summary({"decision": "stop", "level": "strict", "claims": [row]})
    assert "<img" not in out and "&lt;img src=x&gt; # Title" in out and "no quote" in out
