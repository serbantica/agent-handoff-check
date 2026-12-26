---
name: check-agent-data
description: Check data that an agent took from web pages or documents against those sources, claim by claim, before another agent or a person relies on it. Use before handing over research notes, summaries, integration briefs or answers that cite sources.
---

# Check agent data against its source

The next agent has nothing to compare your data with, so it will take it as fact. Check it here first.

This checks that the data says what the source says. It does not check that the source is right.

## Steps

`SKILL_DIR` is the folder of this file. Work in a new temporary folder, `WORK`.

1. **List the claims.** Split the text into claims that can each be true or false alone. Keep the wording. Include limits, conditions, versions, defaults and every number. Do not drop a claim because it looks obvious.
2. **Save each source in full.** For every page or file the text relies on:
   `python3 SKILL_DIR/scripts/check.py save <url-or-file> WORK/sources`
   Read the saved `.txt`, not a summary from a fetch tool and not your memory. If the output says `"complete": false`, do not look for another way to confirm the claim from that source.
3. **Read before you judge.** For each claim, find the passage about it. Then look for what limits it, in the whole text: exceptions, "except", "only", "unless", "up to", another product or plan, a different unit, a word of doubt such as "may".
4. **Give one verdict per claim.**
   - `confirmed`: the source says this, with nothing left out that would change what a reader does.
   - `partly`: true as far as it goes, but an exception, a condition or a doubt is missing.
   - `contradicted`: the source says something else.
   - `not_found`: the source was read in full and does not say it.
   - `not_verifiable`: the source could not be read in full.
   When you hesitate between two verdicts, take the one further from `confirmed`.
5. **Quote.** `confirmed`, `partly` and `contradicted` need a passage copied word for word from the saved text. It must hold every number in the claim. For `partly`, say in `missing` what was left out.
6. **Write** `WORK/verdicts.json`:
   ```json
   {"claims": [{"id": 1, "claim": "...", "source": "<url-or-file>", "verdict": "partly", "quote": "...", "missing": "..."}]}
   ```
7. **Let the script decide:**
   `python3 SKILL_DIR/scripts/check.py judge WORK/verdicts.json WORK/sources --level strict`
   It lowers a `confirmed` or `partly` without a real quote or a complete source. Never edit its output, the saved sources or a quote to change the decision.

## Levels

The person responsible for the flow chooses the level. If nobody did, use `strict`. Never choose a lower one yourself to get past a stop.

| Level | Stops on |
|---|---|
| `relaxed` | contradicted |
| `balanced` | contradicted, not found |
| `strict` | everything that is not confirmed |

## Hand over

- **pass:** hand over the data with the verdict of each claim. A claim that is not confirmed keeps its mark and what is missing. Never pass it on as plain fact.
- **stop:** do not hand the data over. Show the person the claims that stopped it, each with its quote, its source and the date of the source.
