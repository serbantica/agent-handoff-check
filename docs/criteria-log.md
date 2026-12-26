# Criteria change log

Every change to a criterion or a threshold, with the level at which it was made (charter §6). A threshold is never lowered silently.

| Date | Criterion | Before → after | Level (implementation / criteria / intent) | Reason |
|---|---|---|---|---|
| 2026-12-26 | C1-C5 | none → first version | criteria | Agreed with the intent owner one at a time, before any measurement |
| 2026-12-26 | C1, C2, C5 | the model that counts is fixed in `eval.py` (`MAIN_MODEL`) before any run | implementation | Otherwise the best of several models could be chosen after the results |
| 2026-12-26 | C4 | 19 of 20 → 20 of 20 | implementation | A text cut in the middle of a sentence was accepted; the script now looks at how the last paragraph ends |
