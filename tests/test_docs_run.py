import pathlib
import sys
from types import SimpleNamespace as NS

sys.path[:0] = [str(pathlib.Path(__file__).parent.parent), str(pathlib.Path(__file__).parent.parent / "scripts")]
import eval as ev  # noqa: E402
import record_docs_run as run  # noqa: E402

FACTS, PLAIN = run.facts()


def answer(c, perfect=True):
    k, truth = c["key"].split("-")
    if k[0] == "p":
        _, page, sentence, _ = PLAIN[int(k[1:]) - 1]
        return {"verdict": "confirmed", "source": page, "quote": sentence, "source2": "", "quote2": "", "missing": ""}
    r = FACTS[int(k) - 1]
    return {"verdict": "confirmed" if truth == "correct" or not perfect else "partly", "source": r[1], "quote": r[3], "source2": r[2], "quote2": r[4], "missing": ""}


def record(perfect=True, searched=True):
    lib = run.Library()
    page = {p.rsplit("/", 1)[-1][:-3]: p for p in lib.pages}
    ans = {}
    for b in run.briefs():
        said = []
        for i, c in enumerate(b["claims"], 1):
            a = answer(c, perfect)
            for q, s in (("quote", "source"), ("quote2", "source2")):
                a[s] = next((p for p, t in lib.pages.items() if a[q] and a[q] in t), "")
            said.append({"id": i, **a})
        ans[b["id"] + "-skill"] = {"claims": said, "searches": {str(i): ["one", "two"] for i in range(1, 11)} if searched else {}, "calls": 1}
        ans[b["id"] + "-plain"] = {"claims": [{"id": i, "correct": True} for i in range(1, 11)], "calls": 1}
    return {"model": "m", "effort": "", "date": "", "usage": {}, "usd": 0, "answers": ans}


def test_briefs_have_100_of_each_and_never_both_versions():
    briefs = run.briefs()
    keys = [c["key"] for b in briefs for c in b["claims"]]
    assert len(set(keys)) == 200 and sum(k.endswith("wrong") for k in keys) == 100
    assert all(len({c["key"].split("-")[0] for c in b["claims"]}) == 10 for b in briefs)
    assert run.fingerprint() == run.fingerprint()


def test_scores():
    s = ev.score_docs(record())
    assert (s["wrong_confirmed"], s["stops"]["strict"], s["plain_passed"], s["missing_answers"]) == (0, 0, 100, 0)
    assert ev.score_docs(record(perfect=False))["wrong_confirmed"] == 100
    assert ev.score_docs(record(searched=False))["stops"]["strict"] == 100
    s = ev.score_docs({**record(), "answers": {}})
    assert (s["wrong_confirmed"], s["stops"]["relaxed"], s["plain_passed"]) == (100, 100, 0)


class Fake:
    """Plays a fixed list of tool calls, and keeps what it was sent."""

    def __init__(self, steps):
        self.steps, self.sent, self.messages = list(steps), [], self

    def create(self, **k):
        self.sent.append([*k["messages"]])
        step = self.steps.pop(0)
        blocks = [NS(type="tool_use", id=str(i), name=n, input=a) for i, (n, a) in enumerate(step)]
        return NS(content=blocks, stop_reason="tool_use" if step else "end_turn", usage=NS(input_tokens=10, output_tokens=100_000, cache_creation_input_tokens=1000, cache_read_input_tokens=0))


def test_the_loop_runs_tools_logs_searches_and_stops():
    lib = run.Library()
    path = next(iter(lib.pages))
    fake = Fake([[("list_pages", {}), ("search", {"pattern": "([bad"})], [("read_page", {"path": path, "offset": 0}), ("read_page", {"path": "no", "offset": 0})],
                 [("find", {"claim": 1, "words": "pull request"})], [], [("submit", {"claims": [{"id": 1}]})]])
    out = run.session(fake, "claude-sonnet-5-6", "medium", "skill", "x", lib, run.Budget("claude-sonnet-5-6", 100))
    assert out == {"claims": [{"id": 1}], "searches": {"1": ["pull request"]}, "calls": 6}
    results = [r["content"] for m in fake.sent[-1] if m["role"] == "user" and isinstance(m["content"], list) for r in m["content"]]
    assert path in results[0] and lib.pages[path][:100] in results[2] and results[3].startswith("No such page")


def test_the_budget_stops_the_run():
    b = run.Budget("claude-sonnet-5-6", 1.5)
    fake = Fake([[("list_pages", {})]] * 9)
    assert run.session(fake, "claude-sonnet-5-6", "medium", "plain", "x", run.Library(), b) == {"error": "budget"}
    assert len(fake.sent) == 2


def test_long_text_is_cut_around_what_was_searched_for():
    lib = run.Library()
    for r in FACTS:
        assert r[4][:60] in lib.run("search", {"pattern": run.re.escape(r[4][:60])}, {})
        assert r[4][:60] in run.check.cut(next(t for _, t, _ in lib.index if r[4] in t), set(run.check.terms(r[4])), 700)
