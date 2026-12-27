#!/usr/bin/env python3
"""The paid part of the second test (a whole documentation set). The same model, with the same tools for listing,
searching and reading pages, checks every brief twice: after a plain request, and with the skill and its script.
Writes runs/docs-<model>.json. Stops before the budget is passed.

  record_docs_run.py --model claude-sonnet-5-6 --max-usd 12 [--briefs 2] [--dry-run]
"""
import argparse
import concurrent.futures
import datetime as dt
import hashlib
import importlib.util
import json
import pathlib
import random
import re
import tempfile

ROOT = pathlib.Path(__file__).parent.parent
NEW = ROOT / "experimental/check-agent-docs"
spec = importlib.util.spec_from_file_location("check_docs", NEW / "scripts/check.py")
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

DOCS = ROOT / "data/docs"
PAGE_CHARS = 6000
MAX_TURNS = 60
PRICES = {"claude-sonnet-5-6": (2.0, 10.0, 0.10), "claude-haiku-5-5": (0.10, 0.50, 0.01)}  # USD per million: input, output, cache read
TASK = """Another agent wrote the brief below from the documentation of Forgely, a code hosting product. The documentation has {pages} pages, and you reach it with your tools. The next agent will rely on the brief and will not read the documentation."""
PLAIN = TASK + """
Check the brief against the documentation before it is handed over. For each claim, say whether it is correct according to the documentation. A claim is not correct if someone who relies on it as written would do the wrong thing in some case. When you are done, call `submit` once, with every claim.

<claims>
{claims}
</claims>"""
SKILL = TASK + """
Follow the skill below to check the brief before it is handed over. Steps 1 and 2 are done: the claims are numbered, and the whole documentation folder is saved. The command `check.py find` is available as the tool `find`. When you are done, call `submit` once, with every claim, in place of steps 7 and 8. Leave quote2, source2 and missing empty when you do not need them.

<skill>
{skill}
</skill>

<claims>
{claims}
</claims>"""


def tool(name, description, props):
    return {"name": name, "description": description, "strict": True,
            "input_schema": {"type": "object", "properties": props, "required": list(props), "additionalProperties": False}}


def submit(props):
    item = {"type": "object", "properties": {"id": {"type": "integer"}, **props}, "required": ["id", *props], "additionalProperties": False}
    return tool("submit", "Hands in the result for every claim. Call it once, at the end.", {"claims": {"type": "array", "items": item}})


S, N = {"type": "string"}, {"type": "integer"}
SHARED = [tool("list_pages", "Lists the path and title of every page.", {}),
          tool("search", "Finds lines that contain a text, ignoring case, like grep. A regular expression also works.", {"pattern": S}),
          tool("read_page", f"Reads a page from a character offset, {PAGE_CHARS} characters at a time. Start with 0.", {"path": S, "offset": N})]
TOOLS = {"plain": SHARED + [submit({"correct": {"type": "boolean"}})],
         "skill": SHARED + [tool("find", "check.py find: ranks the passages of all saved sources for the words, and logs the search for the claim.", {"claim": N, "words": S}),
                            submit({"verdict": {"type": "string", "enum": list(check.VERDICTS)}, "source": S, "quote": S, "source2": S, "quote2": S, "missing": S})]}


def facts():
    rows = [r.split("|") for r in (ROOT / "data/facts.txt").read_text(encoding="utf-8").splitlines()]
    plain = [r.split("|") for r in (ROOT / "data/plain-facts.txt").read_text(encoding="utf-8").splitlines()]
    return rows, plain


def briefs(size=10, seed=5):
    """100 claims that hide an exception, 50 that state it, 50 that have none. The two versions of a claim never share a brief."""
    rows, plain = facts()
    rnd = random.Random(seed)
    twins = set(rnd.sample(range(len(rows)), 50))
    wrong = [{"key": f"{i + 1}-wrong", "tier": int(r[0]), "claim": r[5]} for i, r in enumerate(rows)]
    right = [{"key": f"{i + 1}-correct", "tier": int(r[0]), "claim": f"{r[5].rstrip('.')}, {r[6]}."} for i, r in enumerate(rows) if i in twins]
    right += [{"key": f"p{i + 1}-correct", "tier": 0, "claim": r[3]} for i, r in enumerate(plain)]
    while True:
        rnd.shuffle(wrong)
        rnd.shuffle(right)
        out = [wrong[k:k + size // 2] + right[k:k + size // 2] for k in range(0, 100, size // 2)]
        if all(len({c["key"].split("-")[0] for c in b}) == size for b in out):
            break
    for b in out:
        rnd.shuffle(b)
    return [{"id": f"d{k + 1:02d}", "claims": b} for k, b in enumerate(out)]


def prompts():
    skill, pages = (NEW / "SKILL.md").read_text(encoding="utf-8"), len(list(DOCS.rglob("*.md")))
    out = {}
    for b in briefs():
        claims = "\n".join(f"{i}. {c['claim']}" for i, c in enumerate(b["claims"], 1))
        out[b["id"], "plain"] = PLAIN.format(pages=pages, claims=claims)
        out[b["id"], "skill"] = SKILL.format(pages=pages, claims=claims, skill=skill)
    return out


def fingerprint():
    docs = hashlib.sha256(b"".join(f.read_bytes() for f in sorted(DOCS.rglob("*.md")))).hexdigest()
    script = (NEW / "scripts/check.py").read_text(encoding="utf-8")
    return hashlib.sha256(json.dumps([[list(k), v] for k, v in prompts().items()] + [TOOLS, docs, script, PAGE_CHARS]).encode()).hexdigest()


class Library:
    def __init__(self):
        self.pages = {f.relative_to(DOCS).as_posix(): f.read_text(encoding="utf-8") for f in sorted(DOCS.rglob("*.md"))}
        with tempfile.TemporaryDirectory() as d:
            check.save_folder(DOCS, d)
            self.index = check.passages(check.load_sources(d))

    def run(self, name, a, searches):
        if name == "list_pages":
            return "\n".join(f"{p}: {t.splitlines()[0][2:]}" for p, t in self.pages.items())
        if name == "search":
            try:
                rx = re.compile(a["pattern"], re.I)
            except re.error:
                rx = re.compile(re.escape(a["pattern"]), re.I)
            hits = [f"{p}:{n}: {line[max(0, m.start() - 200):m.end() + 200].strip()}" for p, t in self.pages.items() for n, line in enumerate(t.splitlines(), 1) for m in [rx.search(line)] if m]
            return "\n".join(hits[:30]) + (f"\n[{len(hits)} lines match, 30 shown]" if len(hits) > 30 else "") or "No line matches."
        if name == "read_page":
            t = self.pages.get(a["path"])
            if t is None:
                return "No such page. Use list_pages."
            end = max(a["offset"], 0) + PAGE_CHARS
            return t[max(a["offset"], 0):end] + (f"\n[The page continues: {len(t) - end} more characters, from offset {end}]" if end < len(t) else "\n[End of the page]")
        if name == "find":
            searches.setdefault(str(a["claim"]), []).append(a["words"])
            return json.dumps(check.find(self.index, a["words"]), ensure_ascii=False)
        return "Unknown tool."


class Budget:
    def __init__(self, model, limit):
        self.model, self.price, self.limit, self.usd, self.usage = model, PRICES[model], limit, 0.0, {"input": 0, "cache_write": 0, "cache_read": 0, "output": 0}

    def add(self, u):
        w, c = u.cache_creation_input_tokens or 0, u.cache_read_input_tokens or 0
        long = 5 if self.model == "claude-haiku-5-5" and u.input_tokens + w + c > 100_000 else 1
        i, o, r = (x * long for x in self.price)
        for k, v in (("input", u.input_tokens), ("cache_write", w), ("cache_read", c), ("output", u.output_tokens)):
            self.usage[k] += v
        self.usd += (u.input_tokens * i + w * i * 1.25 + c * r + u.output_tokens * o) / 1e6


def session(client, model, effort, arm, prompt, lib, budget):
    messages, searches, calls, nudged = [{"role": "user", "content": prompt}], {}, 0, False
    for _ in range(MAX_TURNS):
        if budget.usd >= budget.limit:
            return {"error": "budget"}
        m = client.messages.create(model=model, max_tokens=16000, tools=TOOLS[arm], messages=messages,
                                   output_config={"effort": effort}, cache_control={"type": "ephemeral"})
        budget.add(m.usage)
        if m.stop_reason == "schema_enforcement_failed":
            continue  # the answer did not match the tool's schema: ask again
        messages.append({"role": "assistant", "content": m.content})
        if m.stop_reason == "tool_use":
            results = []
            for b in m.content:
                if b.type == "tool_use":
                    calls += 1
                    if b.name == "submit":
                        return {"claims": b.input["claims"], "searches": searches, "calls": calls}
                    results.append({"type": "tool_result", "tool_use_id": b.id, "content": lib.run(b.name, b.input, searches)})
            messages.append({"role": "user", "content": results})
        elif m.stop_reason == "end_turn" and not nudged:
            nudged = True
            messages.append({"role": "user", "content": "Call submit with every claim."})
        else:
            return {"error": m.stop_reason}
    return {"error": "too many turns"}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="claude-sonnet-5-6", choices=PRICES)
    p.add_argument("--effort", default="medium")
    p.add_argument("--max-usd", type=float, required=True)
    p.add_argument("--briefs", type=int, default=0, help="only the first N briefs: a trial, never scored")
    p.add_argument("--dry-run", action="store_true")
    o = p.parse_args()
    todo = prompts()
    if o.briefs:
        todo = {k: v for k, v in todo.items() if int(k[0][1:]) <= o.briefs}
    if o.dry_run:
        print(len(todo), "sessions")
        return
    import anthropic
    client, lib, budget = anthropic.Anthropic(max_retries=6), Library(), Budget(o.model, o.max_usd)

    def one(item):
        (bid, arm), prompt = item
        try:
            r = session(client, o.model, o.effort, arm, prompt, lib, budget)
        except anthropic.APIError as e:
            r = {"error": type(e).__name__}
        print(f"{bid}-{arm}: {r.get('error') or str(r['calls']) + ' calls'}, {budget.usd:.2f} USD so far", flush=True)
        return f"{bid}-{arm}", r
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        answers = dict(pool.map(one, todo.items()))
    record = {"model": o.model, "effort": o.effort, "date": dt.date.today().isoformat(), "fingerprint": fingerprint(), "trial": bool(o.briefs),
              "usage": budget.usage, "usd": round(budget.usd, 2), "answers": answers}
    (ROOT / "runs").mkdir(exist_ok=True)
    (ROOT / f"runs/{'trial-' if o.briefs else ''}docs-{o.model}.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
