# How the code works

For a reader who does not write Python every day. The whole check is one file, [`check.py`](../skills/check-agent-data/scripts/check.py), with no libraries to install.

The idea is a division of labour. A model reads and gives a verdict, because only a model can tell that two sentences mean the same thing. But a model can also be wrong and sound certain. So a small script has the last word, and it follows one rule: **it can lower a verdict, never raise it.**

It works in four steps. Each piece of code below is copied from the file, and a test fails if the two stop being identical.

## 1. Was the source read in full?

An agent often gets half a page, a login screen or a summary, and does not say so. The script looks for signs of that and writes down every reason it finds. These are two of them:

```python
    if declared is not None and received is not None and received < declared:
        out.append(f"received {received} of {declared} bytes")
    if is_html and "<html" in raw.lower() and "</html>" not in raw.lower():
        out.append("the page ends before its closing tag")
```

The first compares the size that the server announced with what arrived. The second knows that every complete web page ends with the same closing mark. If any reason is found, no claim from that source can be "confirmed".

A PDF, a Word file or an image is refused, with the advice to convert it to text first. Searching its raw bytes would only look like reading.

**What it cannot see:** a text file cut exactly between two sentences looks complete.

## 2. Is the quote really there?

For a "confirmed", the model has to copy the passage that proves it. The script then searches for that passage in the saved source:

```python
        q = plain(c.get("quote") or "")
        if len(q.split()) < MIN_QUOTE_WORDS:
            return "unproven", [f"no quote of at least {MIN_QUOTE_WORDS} words"] + partial
        if q not in plain(text):
            return "unproven", ["the quote is not in the source"] + partial
```

`plain` removes what does not change the words: curly quotes, long dashes, bold marks, double spaces. After that, the passage is in the source or it is not. No model takes part in this step, so an invented quote cannot argue its way through. A quote needs at least four words, because "the limit" could be found on any page.

`partial` holds the reasons from step 1, if there were any, so that the report shows them too.

The verdict "unproven" is given only by the script. A model that says "I could not read it all" has a doubt, and you may choose to live with doubts. A quote that is not in the source is not a doubt, so it stops the flow at every level.

**What it cannot see:** a real quote that does not prove the claim. Only the test with planted errors measures that.

## 3. Do the numbers match?

Numbers are where a handoff does the most damage. The script takes every number in the claim and removes the ones found in the quote:

```python
        missing = numbers(c.get("claim", "")) - numbers(c["quote"])
        if missing:
            return "partly", ["numbers not in the quote: " + ", ".join(sorted(missing))]
```

If one is left over, the quote does not prove the claim, and "confirmed" becomes "partly".

## 4. Does the flow stop?

You choose how strict to be. A level is only a list of the verdicts that stop the flow:

```python
STOPS = {  # which verdicts stop the flow, by level
    "relaxed": {"unproven", "contradicted"},
    "balanced": {"unproven", "contradicted", "not_found"},
    "strict": {"unproven", "contradicted", "not_found", "partly", "not_verifiable"},
}
```

"Unproven" is on every list. One claim is enough to stop:

```python
    stop = not rows or any(r["stops"] for r in rows)
```

The words `not rows` matter: if no claims arrive at all, the flow stops too. An empty report must never look like a clean one.

## An example, from start to end

The agent claims "Up to 5,000 requests an hour", marks it "confirmed" and quotes "You can make up to 500 requests per hour".

1. The source was read in full, so the check goes on.
2. If the quote is not in the source, the verdict becomes "unproven" and the flow stops, on every level.
3. If it is there, the number 5,000 is still missing from it, so the verdict becomes "partly".
4. On strict the flow stops, and the report gives the reason: "numbers not in the quote: 5000". On balanced the claim passes, but it carries that mark.

## Who runs the check

If the agent runs the script, it also writes the copies of the sources that the script reads. `verify` closes that gap: it takes only the list of verdicts and reads every source again by itself. The [GitHub Action](../action.yml) uses it, so the decision is made outside the agent, at the level written in the workflow.

**What it cannot see:** a claim that the agent left off the list. It also stops when a page has changed and the quote is no longer there, which is a reason to look again.

## Who tests the test

[`eval.py`](../eval.py) tries to fool the script on every change: 300 invented quotes, and 20 sources that were cut off, unreachable, behind a login or replaced by a summary. The results are on the case page.

A second version, in [`experimental/check-agent-docs`](../experimental/check-agent-docs), works on many pages: its script also asks for proof that all of them were searched. It has not been measured with a real model.
