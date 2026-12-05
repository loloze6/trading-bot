# Topic 63: a book admitted or dropped by the sign of a tiny return

Status: open  
Where: the portfolio's rules (`orchestration/combine/card.md`, rule 2 "admit")  
Opened: 2026-12-05, by the designer, from v16 (`combine/portfolios/v16/portfolio.json`)

## Question
**Should a book leave the portfolio when its return in one of its boxes is below zero by an amount no one could tell
from zero?**

## Seen
- Rule 2 admits a book only if "its return above 0 in each of its boxes".
- v16 was built on the changed records (the stable-bars sample and the 4 records on 25 coins). It keeps 14 books
  against v15's 17. The 3 dropped:

| Book | Its box | Return there, a day | What changed in its record |
|---|---|---|---|
| 011-01 weekend rise reverses Monday | falling calm long | -0.00001 (-0.1 bps) | stable bars |
| 026-03 Saturday continuation with weekly trend | choppy calm short | -0.00002 (-0.2 bps) | 9 more coins |
| 026-04 heavy-weekend falls continue | rising agitated short | -0.00281 | 9 more coins |

  One entered: 026-04 …extends-week.
- On the same records: **v8 Sharpe 2.079, v15 2.073, v16 2.006** (`v8/` and `v15/measured_again.json`). The fixed
  rules, choosing again, choose worse than the versions they chose before.
- Of the 119 books v16 leaves out, 15 fail on a box return at or below 0. For 2 of them the return is within 0.3 bps
  a day of zero, and for 5 within 3 bps.

## Why it matters
A record that shifts by noise (more coins, stable bars) moves books in and out, and the portfolio pays for it. Each
new version is then a coin toss on those books, not a better choice.

## Options
| Option | Gain | Risk |
|---|---|---|
| A. "Does not lose in its box": dropped only when the box's return is clearly below 0 (its t-statistic below a set value, as step 5 reads a mean) | the cliff goes; one standard measure | a book that truly loses a little in a box stays in |
| B. A band: dropped below -x bps a day | simple | x is a number picked by hand |
| C. Keep as is | none | versions keep swinging on noise |

Recommended: A, because it uses the same kind of test step 5 already uses, applies one rule to every box, and does not
need a hand-picked number. To measure first: v16 rebuilt under A, on the same records as v8 and v15.

## Decisions
| Date | Decision | By | Why | Rejected, and why |
|---|---|---|---|---|

## Status and next
Waiting for the operator's go to measure option A (one rebuild, no shared code).
