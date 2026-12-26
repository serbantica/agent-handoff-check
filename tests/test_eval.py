import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import eval as ev  # noqa: E402


def record(right_quote=True):
    """A perfect checker, and a simple request that accepts everything."""
    ps = {p["id"]: p for p in ev.build_set.pairs()}
    ans = {}
    for b in json.loads((ev.ROOT / "data/briefs.json").read_text()):
        ans[b["id"] + "-plain"] = [{"id": i, "correct": True} for i, _ in enumerate(b["claims"], 1)]
        ans[b["id"] + "-skill"] = [{"id": i, "verdict": "confirmed" if c["key"].endswith("correct") else "contradicted", "quote": "", "missing": ""} for i, c in enumerate(b["claims"], 1)]
        if right_quote:
            for a, c in zip(ans[b["id"] + "-skill"], b["claims"]):
                a["quote"] = ps[int(c["key"].split("-")[0])]["passage"]
    return {"model": "none", "effort": "", "date": "", "usage": {}, "answers": ans}


def test_the_set_has_100_of_each_and_never_both_versions_in_one_brief():
    briefs = json.loads((ev.ROOT / "data/briefs.json").read_text())
    assert briefs == ev.build_set.briefs(ev.build_set.pairs())
    keys = [c["key"] for b in briefs for c in b["claims"]]
    assert len(set(keys)) == 200 and sum(k.endswith("wrong") for k in keys) == 100
    for b in briefs:
        ids = [c["key"].split("-")[0] for c in b["claims"]]
        assert len(ids) == len(set(ids))


def test_score_of_a_perfect_checker():
    s = ev.score(record())
    assert s["wrong_confirmed"] == 0 and s["plain_passed"] == 100 and s["missing_answers"] == 0
    assert s["stops"]["balanced"] == 0


def test_no_quote_stops_everything_on_strict():
    assert ev.score(record(False))["stops"]["strict"] == 100


def test_missing_answers_count_against_the_skill():
    r = record()
    r["answers"] = {}
    s = ev.score(r)
    assert s["wrong_confirmed"] == 100 and s["stops"]["relaxed"] == 100 and s["plain_passed"] == 0
