---
line: 7.e profitable but not proven
backtest: 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.5411 USD
---
## Findings
- **F1:** Most of the book's gain is the market's own rise, not timing: on the 547 rising-calm days the book earned 44.59 bps a day, of which 26.39 bps came from the drift (mean position 0.90 times the coin's mean daily return) and only 18.20 bps from timing (timing Sharpe 0.92 against the book's 2.23 and holding's 1.90).
- **F2:** The timing gain sits almost entirely after a large rise anywhere in the last few days. On regime days whose largest swing-scaled one-day move in the last 5 days was above 2, timing earned 100.73 bps a day (199 days, position 1.30), and the coin's next day returned 114.06 bps. In the 0-to-1 and 1-to-2 buckets timing was -1.18 and 6.26 bps (314 and 275 days), with next-day returns of 16.34 and 19.43 bps.
- **F3:** The tested measure, one day's swing-scaled rise read on one 5-day grid cell, is fragile to where the grid starts. Its slope t on the 5-day excess return ranged from -1.80 to 3.14 across the five grid offsets (about 150 cases each), so whether the big day happens to fall on a grid bar decides the reading, which fits the verdict's t of 1.84.
- **F4:** The 5-day continuation is carried by the largest days, not graded smoothly. On the offset-0 grid, days with a swing-scaled rise above 1 were followed by +10.06 % excess over 5 days (22 cases, t 2.11). Rises between 0 and 1 were followed by -0.16 % (58 cases, t -0.18).
- **F5:** A swing-scaled 10-day rise predicts the next 5 days on every grid offset (slope t 2.53 to 3.27, about 150 cases each; top quartile +5.17 % excess, t 2.00). This repeats ideas the map already holds in rising calm ("calm ten day rise continuation", "calm swing scaled rise continues"), so it is not new.
- **F6:** The book's gain is spread over coins and windows but leans on a few. ZEC earned 137.67 bps a day on 57 days and w14 and w15 earned 72.07 and 73.51 bps on 453 days, while w13 (-117.95 bps, 43 days) and w18 (5.54 bps, 209 days) earned little or lost.

## Ideas
- `063-01.d2.e1.e1.e1.e1.e1.e2.e1_recent-big-day-continues` (from F2, F3, F4): In a rising, calm market, the larger the largest one-day rise of a coin over its past 5 days, measured in its usual daily swing of the past 20 days, the more the coin rises over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
