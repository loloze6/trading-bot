---
line: 7.c no effect
backtest: 110-02_close-recovery-off-low_1d
idea tested: 110-02_close-recovery-off-low
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4166 USD
---
## Findings
- **F1:** In falling agitated markets the close's height above the day's low, in units of the 20-day mean range, does not predict the excess return at any horizon tried: the day-clustered slope t is -1.52 at 1 day, -0.01 at 3 days, -0.08 at 5 days and 0.06 at 10 days. The lower shadow alone gives -0.70, 0.13, -2.08 and 0.13. Step 5 also had 889 cases with t -1.20 and a top third at -0.63 %.
- **F2:** In the 3-day quintiles of recovery off the low, the bottom quintile, where the close sits nearest its low, had the largest excess rise: +3.46 % (t 3.57, 31 cases). The middle quintiles were +0.41 %, +0.19 % and -0.73 %. The quintiles of shadow length point the same way: the two shortest shadows gave +2.11 % and +2.96 %, the longest +1.00 %. So the absorption the brief describes is not rewarded.
- **F3:** What the market did instead is rise the day after a close far below the day's high. The 1-day slope on (high - close) / 20-day range has t +1.92, falling to 1.80 at 2 days and 1.38 at 3 days. Its top quintile (0.99 ranges off the high) earned +1.11 % excess the next day (t 2.75, 90 cases), against +0.10 % to +0.40 % in the other quintiles.
- **F4:** The same reversal shows in the day's own return in range units. The 1-day slope t is -1.71 (-2.03 for the raw daily return), and the body (close - open) has t -1.88. The bottom quintile (-0.65 ranges) earned +1.39 % excess the next day (t 3.33, 90 cases), while the top quintile earned -0.18 %. Down days earned +0.97 % (194) against -0.17 % on up days (328).
- **F5:** The close-off-the-high slope is positive in every coin (t from 0.94 for ZEC to 1.71 for LTC) and every year (0.56 to 1.52). The daily-return reversal is negative in every coin (-0.89 to -1.81) and in 2018 (-2.40), 2020 (-3.11) and 2021 (-0.22), but positive in 2019 (+1.49).
- **F6:** These next-day moves are larger than a trade's cost of 0.29 %: about +1.1 % to +1.4 % excess in the strongest quintile. Falling agitated bars as a whole also drifted up, with excess means of +0.25 % at 1 day (t 1.42, 455 cases), +0.78 % at 3 days (t 1.55, 150) and +1.59 % at 5 days (t 1.74, 90).

## Ideas
- `110-02.c1_weak-close-next-day-rebound` (from F3, F5, F2, F6): In a falling, agitated market, the farther a day closes below its high, measured against the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next day.
- `110-02.c2_down-day-one-day-reversal` (from F4, F5, F2, F6): In a falling, agitated market, the larger a day's fall from the previous close, measured against the coin's average daily high-to-low range over the past 20 days, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
