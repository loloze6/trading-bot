# Topic 86: a final test read as one block over nine years cannot see that a portfolio stopped earning

Status: open (noted for the operator, nothing built, no pass line changed)  
Where: the final test (`orchestration/combine/helper/final_test.py`, `common/path_to_live.md`), and the honest figure  
Opened: 2026-12-25, by the 1M study's checker (`runs/study_1m/fast/checker/CHECKS.md` part 30)

## Question
How does the path to live say, beside "this record is real", whether the portfolio still earns now?

## Seen
- v8's final test, on whole records, passes its five checks (Sharpe 1.496, Calmar 1.362). On the same 7 coins it has made nothing since January 2025: -0.2 % a year (error 5), Sharpe -0.03; 2025 +3.5 %, 2026 -5.9 %.
- **It would have passed with a loss of 16 % over those 20 months** (a steady loss taken from each day until a check fails; Calmar fails first).
- Fair to v8: one of its four earlier stretches of that length made nothing either (-0.5 % a year) and it recovered. Against it: drawn from its days to 2024, 20 months as poor come 2 times in 100.
- On its own 24 coins: about 0 since January 2025 too (finding 74 of `runs/STUDY_1M_RUN.md`).

## Why it matters
"Passed the final test" is read as "it works"; it says "it worked, over nine years, for real".

## Options
| Option | Gain | Risk |
|---|---|---|
| A. The test's report shows, beside the block, the last 20 months or so: gain, its error, and how often as poor a stretch comes by chance from the days before | the reader sees the present; no new gate | none on the choice; a recent stretch is short and noisy, to be said |
| B. A sixth check on the recent stretch | a portfolio that stopped would fail | few days: good portfolios would fail by chance; a new threshold |

Recommended: **A** (visibility, not control).

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|
| | | | | |

## Links
`runs/STUDY_1M_RUN.md` findings 74, 78; topics 79, 83, 84.
