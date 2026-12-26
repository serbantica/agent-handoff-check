#!/usr/bin/env python3
"""Builds data/docs: the documentation set of an invented product, "Forgely", used by the second test.

The pages are real GitHub documentation (github/docs, CC BY 4.0), changed: the product is renamed, and the invented
facts of data/facts.txt are added, each rule on one page and its exception on another. The limits of
the original (sentences, table rows and list items with a number and a unit) are removed, so that nothing contradicts
the invented ones. The names and numbers are invented so that a model cannot answer from memory.

  build_docs.py <checkout of github/docs>
"""
import functools
import json
import pathlib
import random
import re
import subprocess
import sys

import yaml

ROOT = pathlib.Path(__file__).parent.parent
OUT = ROOT / "data/docs"
SECTIONS = ["packages", "pages", "webhooks", "repositories", "rest", "graphql", "actions/reference", "actions/concepts", "codespaces/managing-codespaces-for-your-organization", "codespaces/developing-in-a-codespace", "codespaces/setting-up-your-project-for-codespaces", "organizations/managing-programmatic-access-to-your-organization", "organizations/organizing-members-into-teams", "organizations/managing-organization-settings"]
IF = re.compile(r"\{%-?\s*(ifversion|if)\s+([^%]*?)-?%\}((?:(?!\{%-?\s*(?:ifversion|if)\s).)*?)\{%-?\s*endif\s*-?%\}", re.S)
DATA = re.compile(r"\{%-?\s*(?:indented_data_reference|data)\s+(reusables|variables)\.([\w.-]+)[^%]*%\}")


@functools.lru_cache(None)
def variables(f):
    return yaml.load(f.read_text(encoding="utf-8"), Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader))


def conditions(t):
    def pick(m):
        parts = re.split(r"\{%-?\s*(elsif\s+[^%]*?|else)\s*-?%\}", m[3])
        branches = [(m[2], parts[0])] + [(c[5:].strip() if c.startswith("elsif") else "fpt", b) for c, b in zip(parts[1::2], parts[2::2])]
        return next((b for c, b in branches if re.search(r"(?<!not )\bfpt\b", c)), "")
    while IF.search(t):
        t = IF.sub(pick, t)
    return t


def render(t, src, depth=0):
    def fill(m):
        if depth > 6:
            return ""
        if m[1] == "reusables":
            f = src / "data/reusables" / (m[2].replace(".", "/") + ".md")
            return render(f.read_text(encoding="utf-8"), src, depth + 1).strip() if f.exists() else ""
        file, *rest = m[2].split(".")
        v = variables(src / f"data/variables/{file}.yml")
        for k in rest:
            v = v.get(k, "") if isinstance(v, dict) else ""
        return render(str(v), src, depth + 1).strip()
    return DATA.sub(fill, conditions(t))


def page(f, src):
    t = render(f.read_text(encoding="utf-8"), src)
    title = re.search(r"^title:\s*(?:>-?\s*\n\s*)?(.+)$", t, re.M)
    title = title[1].strip("'\" ") if title else f.stem.replace("-", " ").capitalize()
    t = re.sub(r"\A---.*?\n---\n", "", t, flags=re.S)
    t = re.sub(r"\{%-?\s*octicon[^%]*?aria-label=\"([^\"]+)\"[^%]*%\}", r"\1", t)
    t = re.sub(r"\{%.*?%\}|<!--.*?-->", "", t, flags=re.S)
    t = re.sub(r"\[AUTOTITLE\]\(([^)]*)\)", r"[the page about \1](\1)", t)
    t = f"# {title}\n\n" + re.sub(r"\n{3,}", "\n\n", t).strip() + "\n"
    for a, b in (("GitHub", "Forgely"), ("github", "forgely"), ("GITHUB", "FORGELY"), ("Octocat", "Forgecat"), ("octocat", "forgecat")):
        t = t.replace(a, b)
    return t


NUM = r"(?:\d[\d,.]*\+?|one|two|three|four|five|six|seven|ten|fourteen|thirty|ninety)"
UNIT = r"(?:seconds?|minutes?|hours?|days?|weeks?|months?|years?|KB|MB|GB|TB|KiB|MiB|GiB|bytes|characters|requests?|times?|topics?|rulesets?|reviewers?|repositories|members|people|files?|assets|cores?|runners?|jobs?|levels?|workflows?|variables|secrets|codespaces?|teams?|branches|entries|domains?|pull requests?|paths|commits|versions|lines|attempts|webhooks?|nodes|points|objects|per)"
LIMIT = re.compile(rf"\b{NUM}[ -](?:\w+[ -]){{0,2}}{UNIT}\b|\b(?:up to|maximum of|limit(?:ed)? (?:of|to)|at least|more than|at most|no more than) {NUM}\b", re.I)


def drop_limits(text):
    out, code = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            code = not code
        elif not code and LIMIT.search(line):
            if re.match(r"\s*(\||[*-] |\d+\. )", line):
                continue
            line = " ".join(x for x in re.split(r"(?<=[.!?])\s+", line) if not LIMIT.search(x))
        out.append(line)
    return "\n".join(out)


def find(pages, name):
    hits = [p for p in pages if p == name + ".md" or p.endswith("/" + name + ".md")]
    assert len(hits) == 1, (name, hits)
    return hits[0]


def insert(text, sentence, rnd):
    """Adds the sentence to the end of an ordinary paragraph, never in code, tables or lists."""
    blocks, code, spots = text.split("\n\n"), False, []
    for i, b in enumerate(blocks):
        inside = code or "```" in b
        code ^= b.count("```") % 2 == 1
        if not inside and re.match(r"[A-Z]", b) and b.rstrip().endswith(".") and len(b.split()) > 12 and "\n" not in b.strip():
            spots.append(i)
    i = rnd.choice(spots)
    blocks[i] = blocks[i].rstrip() + " " + sentence
    return "\n\n".join(blocks)


def main():
    src = pathlib.Path(sys.argv[1])
    pages = {}
    for s in SECTIONS:
        for f in sorted((src / "content" / s).rglob("*.md")):
            if f.name in ("index.md", "webhook-events-and-payloads.md"):
                continue
            t = drop_limits(page(f, src))
            if 200 < len(t.split()) < 4500 and len([b for b in t.split("\n\n") if re.match(r"[A-Z]", b) and b.rstrip().endswith(".") and len(b.split()) > 12]) > 1:
                pages[str(f.relative_to(src / "content")).replace("github", "forgely")] = t
    rnd, facts = random.Random(11), []
    for name in ("facts.txt", "plain-facts.txt"):
        for line in (ROOT / "data" / name).read_text(encoding="utf-8").splitlines():
            r = line.split("|")
            for page_name, sentence in ([(r[1], r[3]), (r[2], r[4])] if r[0] != "0" else [(r[1], r[2])]):
                path = find(pages, page_name)
                pages[path] = insert(pages[path], sentence, rnd)
                facts.append(sentence)
    whole = "\n".join(pages.values())
    assert all(whole.count(x) == 1 for x in facts)
    for old in OUT.rglob("*.md"):
        old.unlink()
    for path, t in pages.items():
        (OUT / path).parent.mkdir(parents=True, exist_ok=True)
        (OUT / path).write_text(t, encoding="utf-8")
    commit = subprocess.run(["git", "-C", str(src), "rev-parse", "HEAD"], capture_output=True, text=True, check=True).stdout.strip()
    (ROOT / "data/docs-source.json").write_text(json.dumps({"repo": "github/docs", "commit": commit, "licence": "CC BY 4.0", "changes": "product renamed to an invented one; sentences with limits removed; 250 invented sentences added; templates filled in", "pages": len(pages)}, indent=1) + "\n")
    print(len(pages), "pages,", sum(len(t.split()) for t in pages.values()), "words")


if __name__ == "__main__":
    main()
