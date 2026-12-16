---
line: 7.b inconclusive
backtest: 107-03.e1.e3.e1_swing-counted-calm-climb_1d
idea tested: 107-03.e1.e3.e1_swing-counted-calm-climb
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3983 USD
---
## Findings
- **F1:** The tested effect points the way the idea predicts but is too weak for this sample. Step 5's forecast coefficient is positive at t 1.38 over 335 independent cases on 180 days. On the explore half's 5-day grid I get the same sign at t 1.35 over 149 cases on 105 days, with the 20-day return as control (its own t is -0.12).
- **F2:** The effect is graded in the predicted order. Forecast terciles on the 5-day grid earn an excess 5-day return of +0.32 %, +1.95 % and +5.15 % (63, 63 and 64 cases). On the non-overlapping 10-day grid the terciles earn +0.7 %, +3.4 % and +8.1 % (29, 29 and 30 cases), and 70 % of the top tercile's cases end up.
- **F3:** The weak t comes from too few cases, not from a split signal. Every subset has a positive coefficient: BTC alone t 1.44 (61 cases), ETH alone t 1.27 (51), the other coins t 1.28 (37). Two coins supply 140 of the 190 regime cases, so most of the test rests on BTC and ETH.
- **F4:** The early years dilute the effect without reversing it. On the 5-day grid the coefficient's t is 0.47 up to 2018 (46 cases) against 1.91 from 2019 on (103 cases), and 1.76 with 2017 left out. On the 20-day non-overlapping grid it reaches t 2.11 over only 31 cases.
- **F5:** The brief's own footprint, the share of up days over 20 days, adds nothing at the same 20-day return (t 0.01 at 5 days, -0.86 at 20 days). Its terciles earn the same +3.0 %, +2.9 % and +3.1 % over 5 days. What carries the effect is the climb measured in usual swings, not steadiness as a count of up closes.
- **F6:** The size is positive but cannot be told from 0. The unusual move is +0.77 % per case over 5 days (strength 0.056, t 0.96 on 249 days). It is still 2.4 times the 0.32 % cost of a trade, so a clearer reading needs more cases, not a larger horizon or threshold.

## Ideas
- `107-03.e1.e3.e1.b1_swing-counted-climb-more-coins` (from F1, F2, F3, F4, F6): In a rising, calm market, the larger a coin's 20-day rise counted in its own usual 20-day swings (the 20-day return over the daily return swing scaled to 20 days), the more the coin rises over the next 5 days, at the same size of 20-day return.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
