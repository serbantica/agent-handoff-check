#!/usr/bin/env python3
"""data/pairs.txt -> data/briefs.json: 100 correct and 100 planted wrong claims in briefs of about 12.

Each line of pairs.txt: source|error type|passage in the source|correct claim|wrong claim.
The two versions of a claim never share a brief, so that one cannot give the other away."""
import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(ROOT / "skills/check-agent-data/scripts"))
import check  # noqa: E402

SOURCES = {"R": "github-rest-limits", "S": "github-search", "G": "github-graphql-limits", "A": "github-actions-limits", "C": "k8s-cronjob", "T": "k8s-ttl"}
TYPES = {"E": "lost exception", "N": "lost nuance", "M": "value from another place", "D": "doubt turned into fact"}


def pairs():
    out = []
    for i, line in enumerate((ROOT / "data/pairs.txt").read_text(encoding="utf-8").splitlines(), 1):
        src, kind, passage, right, wrong = line.split("|")
        out.append({"id": i, "source": SOURCES[src], "type": TYPES[kind], "passage": passage.replace(" / ", " | ") if src == "A" and kind == "M" else passage, "correct": right, "wrong": wrong})
    return out


def briefs(all_pairs, size=12, seed=7):
    rnd, out = random.Random(seed), []
    for name in SOURCES.values():
        mine = [p for p in all_pairs if p["source"] == name]
        rnd.shuffle(mine)
        n = max(1, round(len(mine) / size))
        for part in (mine[i::n] for i in range(n)):
            for flip in (0, 1):
                claims = [{"key": f"{p['id']}-{'wrong' if (i + flip) % 2 else 'correct'}", "claim": p["wrong" if (i + flip) % 2 else "correct"]} for i, p in enumerate(part)]
                rnd.shuffle(claims)
                out.append({"id": f"b{len(out) + 1:02d}", "source": name, "claims": claims})
    return out


if __name__ == "__main__":
    ps = pairs()
    for p in ps:
        text = check.plain((ROOT / f"data/sources/{p['source']}.md").read_text(encoding="utf-8"))
        assert check.plain(p["passage"]) in text, p
    bs = briefs(ps)
    (ROOT / "data/briefs.json").write_text(json.dumps(bs, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(len(ps), "pairs,", len(bs), "briefs of", sorted(len(b["claims"]) for b in bs))
