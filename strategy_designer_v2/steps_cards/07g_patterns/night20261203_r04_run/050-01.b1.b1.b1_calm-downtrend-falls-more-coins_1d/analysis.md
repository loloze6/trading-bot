---
line: 7.g patterns
backtest: 050-01.b1.b1.b1_calm-downtrend-falls-more-coins_1d
idea tested: 050-01.b1.b1.b1_calm-downtrend-falls-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3739 USD
---
## Findings
- **F1:** In falling calm markets, the 3-day fall scaled by the coin's 30-day daily-return swing predicts the short-signed unusual 5-day move in a graded way: Spearman rho −0.207 (p 0.0096, 156 grid cases); by quintile the mean unusual move runs 7.48 %, 0.28 %, 0.35 %, 0.24 % and −0.06 % from the deepest scaled fall to the shallowest; the effect holds when regime age is controlled (OLS slope on s3 −0.023, t −3.18).
- **F2:** The tested measure, the 7-day scaled fall, does not grade the continuation on the same cases: rho −0.061, p 0.45, and the quintile means are not monotone (4.48 %, 0.82 %, −0.67 %, 3.74 %, 0.01 %). The tested idea's 7-day window looks too long to catch the carry-on.
- **F3:** The scaled 1-day return points the same way as F1, but more weakly: rho −0.174, p 0.030, with quintile means falling from 3.79 % (deepest scaled day) to −0.88 % (strongest scaled day).
- **F4:** Inside the oldest third of falling calm periods, the 3-day scaled fall still grades the continuation: tercile means 5.12 %, 1.19 % and 1.11 % (30 cases each). In the whole sample the deepest tercile averages 3.78 %, about 12 times the 0.32 % cost of a trade.
- **F5:** The age of the falling calm period looks like a pattern at first and is not one. The latest quartile (day 55 to 106) shows a +4.23 % unusual move (t 1.83, 23 days) against −1.31 % for the earliest, and old minus young gives Welch t 2.07. But the rank within each coin-window has rho −0.056 (p 0.46), and the old cases sit mostly in 2018 and 2019 (82 of 90). So this is a difference between windows, not a finding to build on.
- **F6:** All falling calm grid cases together give a +1.07 % unusual short move with an ordinary t of 1.57 over 181 cases, which matches the step-5 "no effect". The windows disagree: w8, w9 and w12 are near +3 %, while w13, w14 and w18 are negative. Any idea from these data should be checked on the held-out windows.

## Ideas
- `050-01.b1.b1.b1.g1_calm-downtrend-three-day-falls` (from F1, F2, F3, F4): In a falling, calm market, a coin whose fall over the last 3 days is large against its 30-day daily-return swing keeps falling over the next 5 days, and the further fall grows with how many units of its usual 3-day swing the fall spans.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
