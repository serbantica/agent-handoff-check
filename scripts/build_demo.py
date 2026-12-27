#!/usr/bin/env python3
"""Builds the public page in _site/: the slider over the recorded verdicts, and the skill as a zip. Calls no model.

  build_demo.py        (after npm run eval)
"""
import json
import pathlib
import shutil
import sys
import zipfile

ROOT = pathlib.Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
import eval as ev  # noqa: E402

NAMES = {"claude-haiku-5-5": "Smaller model (Haiku 5.5)", "claude-sonnet-5-6": "Larger model (Sonnet 5.6)"}


def data():
    models = []
    for m, name in NAMES.items():
        rec = json.loads((ROOT / f"runs/first-test/{m}.json").read_text(encoding="utf-8"))
        rows = [{k: r[k] for k in ("claim", "wrong", "verdict", "why")} for r in ev.first_rows(rec)]
        models.append({"name": name, "counts": m == ev.MAIN_MODEL, "claims": rows})
    criteria = json.loads((ROOT / "results/eval.json").read_text(encoding="utf-8"))["criteria"]
    return {"stops": {k: sorted(v) for k, v in ev.check.STOPS.items()}, "models": models,
            "criteria": {k: {"pass": c["pass"], "value": c["value"]} for k, c in criteria.items()}}


def main():
    out = ROOT / "_site"
    out.mkdir(exist_ok=True)
    shutil.copy(ROOT / "demo/index.html", out)
    (out / "data.json").write_text(json.dumps(data(), ensure_ascii=False), encoding="utf-8")
    with zipfile.ZipFile(out / "check-agent-data.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for f in ("SKILL.md", "scripts/check.py"):
            z.write(ROOT / "skills/check-agent-data" / f, f"check-agent-data/{f}")
        z.write(ROOT / "LICENSE", "check-agent-data/LICENSE")


if __name__ == "__main__":
    main()
