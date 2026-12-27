---
name: check-agent-docs
description: Check data that an agent took from web pages or documents against those sources, claim by claim, before another agent or a person relies on it. Use before handing over research notes, summaries, integration briefs or answers that cite sources.
---

# Check agent data against its source

The next agent has nothing to compare your data with, so it will take it as fact. Check it here first.

This checks that the data says what the source says. It does not check that the source is right, and it cannot promise that no exception exists outside what was saved and searched.

## Steps

`SKILL_DIR` is the folder of this file. Work in a new temporary folder, `WORK`.

1. **List the claims.** Split the text into claims that can each be true or false alone, and number them. Keep the wording. Include limits, conditions, versions, defaults and every number. Do not drop a claim because it looks obvious.
2. **Save the sources in full.** Save each page or file the text relies on, or the whole folder when the source is a repository or a documentation set:
   `python3 SKILL_DIR/scripts/check.py save <url-file-or-folder> WORK/sources`
   Read the saved text, not a summary from a fetch tool and not your memory. If a source comes back with `"complete": false`, do not look for another way to confirm the claim from it.
3. **Find the rule.** For each claim, find the passage that states it.
4. **Then look for its exception, everywhere.** A page can be right and still mislead, because the exception is on another page. You cannot read a whole documentation set, so search it, at least twice for each claim and each time with different words:
   `python3 SKILL_DIR/scripts/check.py find WORK/sources <claim-id> "<words>"`
   - First the words of the claim.
   - Then other words for the same thing, as another writer would say it, with the kinds of case that often get their own rule: a plan or account type, a role, who owns or pays, public or private, archived, deleted or new items, forks, drafts, a special mode, a time window, a size.
   - A passage counts as an exception if it is about the same thing, even if it never uses the words of the claim.
   Follow every hint such as "unless", "except" or "depending on" until you know the case it means.
5. **Give one verdict per claim.**
   - `confirmed`: the source says this, and you found no exception that the claim hides.
   - `partly`: a reader who acts on the claim as written would do the wrong thing in some case, because an exception, a condition or a doubt is missing.
   - `contradicted`: the source says something else.
   - `not_found`: the sources were searched and do not say it.
   - `not_verifiable`: the source could not be read in full.
   Do not use `partly` for a neighbouring rule about something else, for a detail that the claim does not deny, for a general note such as "limits may change", or because the claim is shorter than the source.
6. **Quote.** `confirmed`, `partly` and `contradicted` need a passage copied word for word from one saved source, and the name of that source. For `confirmed` it must hold every number in the claim. If the claim joins a rule and its exception from two places, give the passage of the second one in `quote2` and its source in `source2`. For `partly`, say in `missing` what was left out and where it is written.
7. **Write** `WORK/verdicts.json`:
   ```json
   {"claims": [{"id": 1, "claim": "...", "source": "<url-or-file>", "verdict": "partly", "quote": "...", "missing": "..."}]}
   ```
8. **Let the script decide:**
   `python3 SKILL_DIR/scripts/check.py judge WORK/verdicts.json WORK/sources --level strict`
   It lowers a `confirmed` or `partly` without a real quote or a complete source, and a `confirmed` whose exceptions were never searched for. Never edit its output, the saved sources, the search log or a quote to change the decision.

## Levels

The person responsible for the flow chooses the level. If nobody did, use `strict`. Never choose a lower one yourself to get past a stop.

| Level | Stops on |
|---|---|
| `relaxed` | contradicted |
| `balanced` | contradicted, not found |
| `strict` | everything that is not confirmed |

## Hand over

- **pass:** hand over the data with the verdict of each claim and the `covered` line of the report. A claim that is not confirmed keeps its mark and what is missing. Never pass it on as plain fact.
- **stop:** do not hand the data over. Show the person the claims that stopped it, each with its quote, its source and the date of the source.
