# Criteria change log

Every change to a criterion or a threshold, with the level at which it was made (charter §6). A threshold is never lowered silently.

| Date | Criterion | Before → after | Level (implementation / criteria / intent) | Reason |
|---|---|---|---|---|
| 2026-12-26 | C1-C5 | none → first version | criteria | Agreed with the intent owner one at a time, before any measurement |
| 2026-12-26 | C1, C2, C5 | the model that counts is fixed in `eval.py` (`MAIN_MODEL`) before any run | implementation | Otherwise the best of several models could be chosen after the results |
| 2026-12-26 | C4 | 19 of 20 → 20 of 20 | implementation | A text cut in the middle of a sentence was accepted; the script now looks at how the last paragraph ends |
| 2026-12-26 | C6 | none → first version | criteria | Agreed with the intent owner before any measurement. The first test gave one whole page; real agents work from a whole documentation set. C5 stays recorded as failed |
| 2026-12-26 | C1, C2 | measured on one page → measured on a documentation set of 277 pages, with new claims; thresholds unchanged | criteria | Agreed with the intent owner. The first results stay in `runs/first-test/` |
| 2026-12-26 | C6 | the simple request now says when a claim counts as not correct | implementation | Without it, the simple request could lose only because it did not know that a hidden exception counts as an error |
| 2026-12-26 | C1, C2, C6 | second test: ready → not run | implementation | The intent owner decided not to pay for the full run. Until it is run, C1 and C2 show the results of the first test, with its label, and C6 stays not measured |
| 2026-12-27 | C5 | "a fail means that the skill is not published" → "a fail is stated next to the download"; the threshold is unchanged and C5 stays failed | criteria | Decided by the intent owner after the results. C5 counts only missed errors; the quote that a script checks and the pass or stop are guarantees that a simple request does not give |
| 2026-12-27 | C3, C4 | measured on the second version → measured on the version offered for download, the one the model runs used | implementation | The second version moved to `experimental/check-agent-docs`, because no model run has measured it |
| 2026-12-27 | C2, C3 | an invented, missing or too short quote, or a source never saved or changed later: stops only on strict → stops on every level, as "unproven"; thresholds unchanged | implementation | On balanced and relaxed the flow went on with an invented quote. Recorded runs scored again: no change for the model that counts; for the smaller one, correct claims stopped on balanced and on relaxed go from 0 to 2 of 100 |
