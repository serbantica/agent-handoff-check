---
title: "Agent handoff: is the data checked?"
summary: "When one AI step hands data to the next, the person responsible for the result needs to know that it still says what the source says."
thread: "multi-agent-flows"
sector: "Software development"
solution:
  need: "Agent handoff: is the data checked?"
  does: "Compares each claim an agent hands over with its full source, and stops the flow at the level you choose."
  agents: "An installable skill. In the test with real models it found no more errors than a simple request to check; it adds the proof and the stop."
embed:
  title: "How strict should the check be? An animation of what each level lets through and stops"
  url: "https://serbantica.github.io/agent-handoff-check/?embed"
actions:
  - label: "Download the skill"
    url: "https://serbantica.github.io/agent-handoff-check/check-agent-data.zip"
declared_stage: concept
repo: "https://github.com/serbantica/agent-handoff-check"
intent_owner: "Serban (demo); the technical owner of the flow at a real client"
publish_check:
  passed: true
  date: "2026/12/26"
---

# Agent handoff: is the data checked?

> When one AI step hands data to the next, the person responsible for the result needs to know that it still says what the source says.

## The problem

A team connects its product to GitHub. One AI step reads the documentation and hands over a summary: limits, conditions, exceptions. The next one writes the code from that summary.

The documentation allows 5,000 requests an hour, but [only 30 a minute for search](https://docs.github.com/en/rest/search/search#rate-limit). The summary keeps the first number and loses the second. The code passes its tests, and in real use the search stops working.

Nobody sees it happen, because the summary is read by another program, not by a person. That program has nothing to compare it with, so it takes it as fact. The person responsible for the system finds out when something breaks. Checking every line by hand is too slow, and stopping at every doubt makes the system useless.

## What we propose

A check between the two steps. Tools that test whether an AI answer is supported by its sources already exist. What we add is a **validation layer** for the handoff. It is designed to check the data and also its own verdicts, because a wrong "confirmed" is worse than no check.

1. **Each claim is compared with the full source.** It gets a verdict: confirmed, partly right, not found, contradicted, or not verifiable when the source could not be read in full.
2. **A "confirmed" needs proof.** It quotes the passage it relies on, and a script checks that the passage is really in the source.
3. **You choose when it stops.** A relaxed system stops only on contradictions, a strict one on anything not confirmed. What passes without confirmation keeps its mark. Missing or invented proof stops the flow at every level. [The slider](https://serbantica.github.io/agent-handoff-check/) shows what each level lets through, and what it stops for nothing.

It checks that the data matches the source, not that the source is right.

C2, C5 and C6 measure the product: how often it stops for nothing, and whether it is better than simply asking the model to check. C1, C3 and C4 measure the validation layer: whether a "confirmed" can be trusted.

## Where it stands

The skill does not find more errors than a simple request. Given the whole page, simply asking the model to check already caught all 100 wrong claims, with both models we tried. The skill confirmed none of them either.

We offer it for what a simple request does not guarantee: a quote behind every "confirmed", which a script looks up in the source, and a clear pass or stop that a program can act on. The price is the needless stop: on strict it stopped 22 of 100 correct claims, mostly over details that did not matter. On balanced it stopped none. With a smaller model, balanced stopped 2 correct claims, because their quotes could not be accepted, and let 5 of 100 wrong claims through, marked "partly right". **[Download the skill](https://serbantica.github.io/agent-handoff-check/check-agent-data.zip)**.

The checks around it work: no invented quote was accepted, and none of 20 sources that were cut off, unreachable, behind a login or replaced by a summary led to a "confirmed". They are short enough to read: [how the code works](docs/how-the-code-works.md), step by step, in plain words.

That test gave the model one page, always whole. In real work an agent answers from a whole documentation site, and the exception is often on a page it never opened. A second version searches all the pages for exceptions, and a harder test for it is ready: 277 pages and 200 new claims. We chose not to pay for the full run, so we do not know whether it does better. That version is not in the download.

## P — Problem: benefit and beneficiary

### Discovery

**The product**

- **Who uses it, and in what situation:** a team whose agent answers from documentation, online or internal, as one step in a longer flow. A person who signs a text written with AI can use the same check before sending it.
- **What they do today without it, and what hurts:** mostly, the agent selects data with no validation. Nobody notices, because the reader is the next agent, which takes the data as its only source of truth. Accuracy is lost in reading (part of a page), in selecting (a dropped exception) and in handing over (a doubt that arrives as a fact).
- **Who decides to adopt it, or pays:** the technical owner of the flow, who gets the complaint and can install the check.
- **What would make them abandon it after a month:** a balance that does not fit their system. Some flows accept small inaccuracies and cannot bear needless stops; others need every claim confirmed. So the balance is a setting.

**Where validation belongs**

- **Where the product could look fine while working against the beneficiary:** a wrong "confirmed". It makes the next agent trust an error more than before, and nothing shows it from outside.
- **Title test:** yes. It names the moment and the question the technical owner has to answer. The word "agent" stays as a deliberate exception to the retell test, because the reader of this case works with agents.

**Beneficiary:** the technical owner of an agentic flow, who answers for its result.

**Intended benefit:** their flow does not pass on as fact something the source does not say, and it stops only as often as they chose.

### Intent

- **Initial request, as first stated:** "A step in an agentic flow that checks the accuracy of the information found, either in online resources or in the internal documentation." (translated from Romanian)
- **Clarified benefit:** as above. It checks faithfulness to the source, not the truth of the source.
- **How it was clarified:** one question at a time with the intent owner, on 26 December 2026.
- **Long-term satisfaction signal:** OPEN
- **Intent owner:** Serban (demo); the technical owner of the flow at a real client.

**Intent change log:** [docs/intent-log.md](docs/intent-log.md) (explicit changes only)

## C — Criteria

| ID | Criterion | Traces to (intent) | Threshold | Checked in development (CI) | Checked in use (where the user sees it) |
|---|---|---|---|---|---|
| C1 | Wrong claims, planted on purpose, that still get "confirmed" | Nothing false passes as fact | At most 2 of 100 | Recorded run with a real model, scored on every change | Each "confirmed" shows its quote, source and date, so that a person can check it |
| C2 | Correct claims that stop the flow for nothing | Stops only as often as they chose | At most 5 of 100 on strict, 1 of 100 on balanced | The same recorded run | The report names the claims that stopped the flow, and why |
| C3 | Every "confirmed" quotes a passage that is really in the source | Risk: a "confirmed" with no proof | 100% | 300 forged and 100 real quotes, on every change | The script marks the claim "unproven", gives the reason, and the flow stops |
| C4 | A source read only in part never gives "confirmed" | Risk: a verdict on half a page | 20 of 20 seeded cases | 20 broken sources, on every change | The verdict is "not verifiable" or "unproven", with the reason |
| C5 | Errors that pass with the skill, against simply asking the same model to check: one page | The check is worth installing | At most half as many | The recorded run of the first test | The result is stated next to the download |
| C6 | The same, on a documentation set where the exception is on another page | The check is worth installing | At most half as many | The recorded run of the second test | Not applicable: the second version is not offered |

**Automated judges.** The skill's verdicts are given by a model. They are scored against claims whose correct verdict is known, because the errors were planted. The owner has not checked a sample of these claims yet. Details: [docs/judge-agreement.md](docs/judge-agreement.md).

**Criteria change log:** [docs/criteria-log.md](docs/criteria-log.md). A threshold is never lowered silently.

## F — Flow and architecture

```mermaid
flowchart LR
  A[Agent that reads] --> S[Save the full source]
  S --> M[Model: verdict and quote per claim]
  M --> J[Script: is the quote real, is the source whole]
  J -->|pass, with marks| N[Next agent]
  J -->|stop| P[Person who answers for the flow]
  classDef replaceable stroke-dasharray: 5 5
  class A,M,N replaceable
```

| Component | Role | Replaceable | Current choice |
|---|---|---|---|
| Agent that reads | Finds the information and writes the claims | yes | Yours |
| Save step | Reads the full source and says if it is complete | no | `check.py save` |
| Model | Gives a verdict and a quote for each claim | yes | The model of the agent that runs the skill |
| Script | Lowers a "confirmed" without proof, applies the level | no | `check.py judge` |

| Level | Stops on |
|---|---|
| Relaxed | unproven, contradicted |
| Balanced | unproven, contradicted, not found |
| Strict | everything that is not confirmed |

"Unproven" is given only by the script: the quote is missing or not in the source, or the source was never saved or was changed afterwards.

### Decision

- **Chosen:** three levels, defined by which verdicts stop the flow.
- **Rejected:** a confidence score with a threshold.
- **Why:** a person can check a verdict and its quote, but not a score of 0.83.
- **What would reopen it:** a score that predicts the errors on the client's own documents better than the verdicts do.

### Applying this to your system

1. **Discovery with you:** which step hands data to which, what the next step does with it, and what a wrong fact costs you against a needless stop.
2. **Intent and criteria, written together:** we write down what must never pass as fact, and you choose the level. C3 and C4 are likely to carry over; the limits of C1 and C2 are set again for your documents.
3. **Where the check sits in your system:** between the agent that reads and the first one that relies on what it read. A skill only advises the agent, so in your flow the script's exit code has to be what lets the data through. The GitHub Action below does this outside the agent.
4. **Who approves:** the technical owner of the flow approves the level and every change to it.
5. **What CI computes, and what you see in use:** the criteria on every change, on errors planted in your own documents; and for each handoff, the verdicts with quote, source and date.

- **What I need from you:** a sample of documents the agent reads, a few real handoffs, and the person who answers for the result.
- **What you get:** the check in your flow, a test set made from your documents, and the measured limits.
- **Real or simulated in this case:** the documents are real and public. The team and the errors are invented, and the errors were written by the same author as the skill. Your own agent's errors may be of other kinds.

## R — Result

- **Stage:** computed by CI.
- **Criteria results:**

| ID | Threshold | Result | Measured where |
|---|---|---|---|
| C1 | At most 2 of 100 | First test: pass, 0 of 100. Second test: not run | `runs/` (real model) |
| C2 | At most 5 and 1 of 100 | First test: **fail,** 22 on strict, 0 on balanced. Second test: not run | `runs/` (real model) |
| C3 | 100% | 0 of 300 forged quotes accepted, 100 of 100 real ones accepted | CI |
| C4 | 20 of 20 | 20 of 20 | CI |
| C5 | At most half as many | **Fail:** 0 errors pass with the skill, and 0 with a simple request | `runs/first-test/` (real model) |
| C6 | At most half as many | Not measured: only a trial on 3 of 20 texts was run, to see that the test works, and it was not scored | `runs/` (real model) |

- **In-use validation (required):** the report shows each verdict with its quote, source and date. It has not been observed in a real flow.
- **Judge agreement:** not measured yet.
- **Drift observed:** none so far. C4 first gave 19 of 20: a text cut in the middle of a sentence was accepted. It was fixed in the script, not in the threshold ([docs/criteria-log.md](docs/criteria-log.md)).
- **Second model, first test, shown and not counted:** 0 wrong claims confirmed, 11 correct ones stopped on strict, 2 on balanced and on relaxed; the simple request again let no error through.
- **Limits:** the planted errors may be easier than those of a real agent, and in the first test the model always had the whole source. In the second test the product, its numbers and the exceptions are invented, and placed by the same author in real public documentation. The skill cannot promise that no exception exists; it says what was saved and searched. A real quote can still fail to support the claim; only C1 measures that. The check sees only the claims on the list, not the ones that the agent left out. PDF and Word files are refused, not read. A text file cut exactly between two sentences cannot be recognised as cut. The date of the source is shown only if the server gives one. The check does not know whether the source itself is right or out of date.

## O — Only if asked: technical detail

- How the code works, step by step: [docs/how-the-code-works.md](docs/how-the-code-works.md)
- How to install: put the folder [`skills/check-agent-data`](skills/check-agent-data) ([zip](https://serbantica.github.io/agent-handoff-check/check-agent-data.zip)) into `~/.claude/skills/` for Claude Code, or `~/.agents/skills/` for Codex. It needs Python 3 and nothing else. Without other instructions it uses strict; ask for the level you want.
- How to stop a workflow when the check fails: the [GitHub Action](action.yml) reads every source again by itself, so it does not rely on the agent's copies. The person responsible sets the level in the workflow. Files must be in the repository, and web pages must open without a login. The runner opens every address on the list, so on your own runners limit what they can reach.

  ```yaml
  - uses: serbantica/agent-handoff-check@main   # better: a commit you have read
    with:
      verdicts: handoff/verdicts.json
      level: strict
  ```

  Without GitHub: `python3 check.py verify verdicts.json --level strict`, and continue only on exit code 0.
- The slider page: `demo/index.html`, filled from the recorded runs by `scripts/build_demo.py`
- Second version, for a whole documentation set, not measured: [`experimental/check-agent-docs`](experimental/check-agent-docs)
- How to run the tests: `npm run test`, `npm run eval`
- Evals and thresholds: `eval.py`, `results/eval.json`
- Real-model runs: `scripts/record_docs_run.py` (second test), started by hand from the workflow "real model run"; `scripts/record_run.py` (first test)
- Data: `data/pairs.txt` (first test, the claims) and `data/sources/` (GitHub Docs and Kubernetes documentation, CC BY 4.0, with commit in `data/sources/index.json`); `data/facts.txt`, `data/plain-facts.txt` and `data/docs/` (second test: GitHub Docs, CC BY 4.0, changed: the product is renamed to the invented "Forgely", sentences with limits are removed and 250 invented ones added; commit in `data/docs-source.json`; built by `scripts/build_docs.py`)
