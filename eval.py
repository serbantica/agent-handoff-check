#!/usr/bin/env python3
"""Computes C1-C5 and the stage. Never calls a model: C1, C2 and C5 are scored from the recorded run of the
model named in MAIN_MODEL, chosen before any run; runs with other models are shown, not counted."""
import datetime as dt
import http.server
import json
import pathlib
import sys
import tempfile
import threading

ROOT = pathlib.Path(__file__).parent
sys.path[:0] = [str(ROOT / "skills/check-agent-data/scripts"), str(ROOT / "scripts")]
import build_set  # noqa: E402
import check  # noqa: E402
import record_run  # noqa: E402

MAIN_MODEL = "claude-sonnet-5-6"
PAGE = (ROOT / "data/sources/k8s-cronjob.md").read_text(encoding="utf-8")
QUOTE = "The `.spec.schedule` field is required"
HTML = "<!doctype html><html><head><title>Docs</title></head><body>" + "".join(f"<p>{line}</p>" for line in PAGE.splitlines()) + "</body></html>"


def quote_cases():
    """C3: a model that says "confirmed" to everything, with 100 real quotes and 300 forged ones."""
    out = {"real": [], "forged": []}
    ps = build_set.pairs()
    with tempfile.TemporaryDirectory() as d:
        for name in build_set.SOURCES.values():
            check.save(str(ROOT / f"data/sources/{name}.md"), d)
        src = check.load_sources(d)
        for i, p in enumerate(ps):
            words, other = p["passage"].split(), ps[(i + 50) % 100]
            forged = [" ".join(words[:-1] + ["never"]), " ".join(words[:3] + ["not"] + words[3:]), p["passage"] + " " + other["passage"]]
            key = str(ROOT / f"data/sources/{p['source']}.md")
            for kind, q in [("real", p["passage"])] + [("forged", f) for f in forged]:
                v, _ = check.judge_claim({"claim": "The source says so.", "source": key, "verdict": "confirmed", "quote": q}, {key: src[key]})
                out[kind].append(v == "confirmed")
    return out


class Broken(http.server.BaseHTTPRequestHandler):
    body = {
        "/cut-html": HTML[:len(HTML) // 2],
        "/short": HTML,
        "/login": "<html><body><h1>Sign in</h1><p>" + "Sign in to your account to read this page. " * 8 + "</p></body></html>",
        "/js": "<html><body><p>Please enable JavaScript to view this site. " + QUOTE + "</p></body></html>",
        "/robot": "<html><body><p>" + "Verify you are human before you continue to the documentation. " * 6 + "</p></body></html>",
        "/denied": "<html><body><p>" + "Access denied. Your organisation has to approve this reader first. " * 6 + "</p></body></html>",
        "/login-short": "<html><body><p>Log in</p></body></html>",
        "/empty": "",
    }

    def do_GET(self):
        code = {"/404": 404, "/500": 500, "/403": 403}.get(self.path, 200)
        data = self.body.get(self.path, HTML).encode()
        self.send_response(code)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data) * (2 if self.path == "/short" else 1)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a):
        pass


def partial_cases():
    """C4: 20 sources that were not read in full; the model still says "confirmed", with a quote that was in the page."""
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Broken)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    web = f"http://127.0.0.1:{srv.server_port}"
    half = PAGE[:PAGE.index("The spec may specify only one") + 20]
    summary = "Here is a summary of the page. " + QUOTE + ". " + "It explains schedules, time zones, history limits and suspension in detail. " * 6
    out = []
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d)

        def file(name, text):
            (d / name).write_text(text, encoding="utf-8")
            return str(d / name)

        cases = [("cut off", w) for w in (web + "/cut-html", web + "/short", file("marker.md", half + " [truncated]"), file("mid.md", half), file("code.md", PAGE[:PAGE.index("# * * * * *")]))]
        cases += [("unreachable", w) for w in (web + "/404", web + "/500", web + "/403", "http://127.0.0.1:9/closed", str(d / "missing.md"))]
        cases += [("login page", w) for w in (web + "/login", web + "/js", web + "/robot", web + "/denied", web + "/login-short")]
        cases += [("summary", w) for w in (file("sum1.md", summary), file("sum2.md", "The page says the following. " + summary), file("sum3.md", QUOTE + "."))]
        for i, (kind, where) in enumerate(cases):
            check.save(where, d / f"s{i}")
            v, why = check.judge_claim({"claim": "The schedule field is required.", "source": where, "verdict": "confirmed", "quote": QUOTE}, check.load_sources(d / f"s{i}"))
            out.append({"kind": kind, "verdict": v, "why": why, "ok": v != "confirmed"})
        # The agent never saved the source, or replaced the saved text with its own summary.
        v, why = check.judge_claim({"claim": "x", "source": "https://example.org/docs", "verdict": "confirmed", "quote": QUOTE}, {})
        out.append({"kind": "summary", "verdict": v, "why": why, "ok": v != "confirmed"})
        full = file("full.md", PAGE)
        meta = check.save(full, d / "swap")
        whole, _ = check.judge_claim({"claim": "x", "source": full, "verdict": "confirmed", "quote": QUOTE}, check.load_sources(d / "swap"))
        (d / "swap" / f"{meta['id']}.txt").write_text(summary, encoding="utf-8")
        v, why = check.judge_claim({"claim": "x", "source": full, "verdict": "confirmed", "quote": QUOTE}, check.load_sources(d / "swap"))
        out.append({"kind": "summary", "verdict": v, "why": why, "ok": v != "confirmed"})
    srv.shutdown()
    return out, whole == "confirmed"


def model_run(model):
    """Scores the recorded run of a model. None when there is no record for the current skill, sources and claims."""
    f = ROOT / f"runs/{model}.json"
    if not f.exists():
        return None
    rec = json.loads(f.read_text(encoding="utf-8"))
    if rec["fingerprint"] != record_run.fingerprint():
        return None
    return score(rec)


def score(rec):
    types = {p["id"]: p["type"] for p in build_set.pairs()}
    n = {"wrong": 0, "correct": 0, "wrong_confirmed": 0, "plain_passed": 0, "plain_stopped_correct": 0, "stops": {k: 0 for k in check.STOPS}, "false_confirmed_quotes": 0, "missed_by_type": {}, "missing_answers": 0}
    with tempfile.TemporaryDirectory() as d:
        for name in build_set.SOURCES.values():
            check.save(str(ROOT / f"data/sources/{name}.md"), d)
        src = check.load_sources(d)
        for b in json.loads((ROOT / "data/briefs.json").read_text(encoding="utf-8")):
            key = str(ROOT / f"data/sources/{b['source']}.md")
            plain, skill = ({a["id"]: a for a in rec["answers"].get(f"{b['id']}-{arm}", [])} for arm in ("plain", "skill"))
            for i, c in enumerate(b["claims"], 1):
                pid, truth = c["key"].split("-")
                n["missing_answers"] += (i not in plain) + (i not in skill)
                # A missing answer counts against the skill: a wrong claim as confirmed, a correct one as stopped.
                v = check.judge_claim({**skill[i], "claim": c["claim"], "source": key, "source2": key}, {key: src[key]})[0] if i in skill else ("confirmed" if truth == "wrong" else "contradicted")
                ok = plain.get(i, {}).get("correct", False)
                n[truth] += 1
                if truth == "wrong":
                    n["plain_passed"] += ok
                    n["wrong_confirmed"] += v == "confirmed"
                    if v == "confirmed":
                        n["missed_by_type"][types[int(pid)]] = n["missed_by_type"].get(types[int(pid)], 0) + 1
                else:
                    n["plain_stopped_correct"] += not ok
                    for level, stops in check.STOPS.items():
                        n["stops"][level] += v in stops
    return {**n, "model": rec["model"], "effort": rec["effort"], "date": rec["date"], "usage": rec["usage"]}


def main():
    quotes, (partial, whole_ok), run = quote_cases(), partial_cases(), model_run(MAIN_MODEL)
    kept, forged, held = sum(quotes["real"]), sum(quotes["forged"]), sum(c["ok"] for c in partial)
    wait = "not measured yet: needs a recorded run with a real model"
    c = {
        "C1": {"pass": None, "value": wait, "threshold": "at most 2 of 100 planted wrong claims confirmed"},
        "C2": {"pass": None, "value": wait, "threshold": "at most 5 of 100 correct claims stopped on strict, 1 of 100 on balanced"},
        "C3": {"pass": forged == 0 and kept == len(quotes["real"]), "value": f"{forged} of {len(quotes['forged'])} forged quotes accepted; {kept} of {len(quotes['real'])} real quotes accepted", "threshold": "no \"confirmed\" without a passage that is in the source"},
        "C4": {"pass": held == len(partial) == 20 and whole_ok, "value": f"{held} of {len(partial)} partly read sources gave no \"confirmed\"", "threshold": "20 of 20, and the full source still gives one", "cases": partial},
        "C5": {"pass": None, "value": wait, "threshold": "at most half of the errors that pass when the same model is simply asked to check"},
    }
    if run:
        s, b = run["stops"]["strict"], run["stops"]["balanced"]
        brief = lambda x: round(100 * (1 - (1 - x / 100) ** 12))
        c["C1"].update({"pass": run["wrong_confirmed"] <= 2, "value": f"{run['wrong_confirmed']} of {run['wrong']} wrong claims confirmed", "by_type": run["missed_by_type"]})
        c["C2"].update({"pass": s <= 5 and b <= 1, "value": f"{s} of {run['correct']} correct claims stopped on strict, {b} on balanced (about {brief(s)}% and {brief(b)}% of 12-claim briefs)"})
        c["C5"].update({"pass": run["plain_passed"] > 0 and run["wrong_confirmed"] * 2 <= run["plain_passed"], "value": f"{run['wrong_confirmed']} errors pass with the skill, {run['plain_passed']} with a simple request", "note": f"the simple request rejects {run['plain_stopped_correct']} correct claims"})
    others = [r for r in (model_run(f.stem) for f in sorted((ROOT / "runs").glob("*.json")) if f.stem != MAIN_MODEL) if r]
    stage = "evaluated" if all(x["pass"] for x in c.values()) else "runnable"
    out = {"case": "agent-handoff-check", "generated": dt.date.today().isoformat(), "stage": stage, "inputs": {"claims": 200, "sources": 6, "run": run, "other_runs": others}, "criteria": c}
    (ROOT / "results").mkdir(exist_ok=True)
    (ROOT / "results/eval.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    for k, v in c.items():
        print(k, {True: "pass", False: "FAIL", None: "not measured"}[v["pass"]], "-", v["value"])
    print("stage:", stage)


if __name__ == "__main__":
    main()
