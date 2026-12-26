#!/usr/bin/env python3
"""The paid part of the first test (one page): the same model checks every brief twice, once with a plain request and once with the skill.
One Message Batch (half price). Writes runs/<model>.json. CI and the site build never call a model.

  record_run.py --model claude-sonnet-5-6 [--dry-run]
"""
import argparse
import datetime as dt
import hashlib
import json
import pathlib
import time

ROOT = pathlib.Path(__file__).parent.parent
PLAIN = """An agent wrote the brief below from the source below. Before the brief goes to the next agent, check it against the source.
For each claim, say whether it is correct according to the source."""
SKILL = """Follow the skill below. Steps 1 and 2 are done: the claims are listed, and the source was saved in full and is given below.
It is the only source, so step 4 means reading all of it. Do steps 3 to 6 and return the content of verdicts.json; leave
quote2 and source2 empty when one passage is enough. The script runs after you.

<skill>
{skill}
</skill>"""


def schema(props):
    item = {"type": "object", "properties": {"id": {"type": "integer"}, **props}, "required": ["id", *props], "additionalProperties": False}
    return {"type": "json_schema", "schema": {"type": "object", "properties": {"claims": {"type": "array", "items": item}}, "required": ["claims"], "additionalProperties": False}}


FORMATS = {
    "plain": schema({"correct": {"type": "boolean"}}),
    "skill": schema({"verdict": {"type": "string", "enum": ["confirmed", "partly", "not_found", "contradicted", "not_verifiable"]}, "quote": {"type": "string"}, "quote2": {"type": "string"}, "source2": {"type": "string"}, "missing": {"type": "string"}}),
}


def prompts():
    skill = (ROOT / "skills/check-agent-data/SKILL.md").read_text(encoding="utf-8")
    out = {}
    for b in json.loads((ROOT / "data/briefs.json").read_text(encoding="utf-8")):
        source = (ROOT / f"data/sources/{b['source']}.md").read_text(encoding="utf-8")
        claims = "\n".join(f"{i}. {c['claim']}" for i, c in enumerate(b["claims"], 1))
        for arm, head in (("plain", PLAIN), ("skill", SKILL.format(skill=skill))):
            out[f"{b['id']}-{arm}"] = f"{head}\n\n<source name=\"{b['source']}\">\n{source}\n</source>\n\n<claims>\n{claims}\n</claims>"
    return out


def fingerprint():
    """A record counts only for the skill, sources and claims that it was made with."""
    return hashlib.sha256(json.dumps([prompts(), FORMATS], sort_keys=True).encode()).hexdigest()


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--model", default="claude-sonnet-5-6")
    p.add_argument("--effort", default="medium")
    p.add_argument("--dry-run", action="store_true")
    o = p.parse_args()
    todo = prompts()
    if o.dry_run:
        print(len(todo), "requests, about", sum(len(t) for t in todo.values()) // 4, "input tokens")
        return
    import anthropic
    client = anthropic.Anthropic()
    batch = client.messages.batches.create(requests=[
        {"custom_id": k, "params": {"model": o.model, "max_tokens": 16000, "messages": [{"role": "user", "content": t}],
                                    "output_config": {"effort": o.effort, "format": FORMATS[k.split("-")[1]]}}} for k, t in todo.items()])
    print("batch", batch.id, flush=True)
    while client.messages.batches.retrieve(batch.id).processing_status != "ended":
        time.sleep(30)
    answers, usage, errors = {}, {"input": 0, "output": 0}, {}
    for r in client.messages.batches.results(batch.id):
        if r.result.type != "succeeded":
            errors[r.custom_id] = r.result.type
            continue
        m = r.result.message
        usage["input"] += m.usage.input_tokens
        usage["output"] += m.usage.output_tokens
        try:
            if m.stop_reason != "end_turn":
                raise ValueError(m.stop_reason)
            answers[r.custom_id] = json.loads(next(b.text for b in m.content if b.type == "text"))["claims"]
        except (ValueError, KeyError, StopIteration) as e:
            errors[r.custom_id] = str(e)
    record = {"model": o.model, "effort": o.effort, "date": dt.date.today().isoformat(), "fingerprint": fingerprint(), "usage": usage, "errors": errors, "answers": dict(sorted(answers.items()))}
    (ROOT / "runs").mkdir(exist_ok=True)
    (ROOT / f"runs/{o.model}.json").write_text(json.dumps(record, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(len(answers), "answers,", len(errors), "errors, usage", usage)


if __name__ == "__main__":
    main()
