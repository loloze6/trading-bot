---
line: 7.c no effect
backtest: 133-04_heavy-volume-lower-sweep-reversal_4h
idea tested: 133-04_heavy-volume-lower-sweep-reversal
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4587 USD
---
## Findings
- **F1:** The tested situation leans the wrong way. After a 4h bar pierces the prior 24-hour low and closes back above it, the excess return is negative at every horizon: -0.144 % over 1 bar (t -2.37, 6440 cases on 1514 days), -0.172 % over 3 bars (t -1.60, 5653 cases), -0.100 % over 6 bars (t -0.62) and -0.124 % over 12 bars (t -0.41). The test's own measure agrees: the volume slope has t -0.16, the top third by volume has a mean excess of -0.11 %, and the total move per case is -0.02 % against a cost of 0.31 % per trade.
- **F2:** None of the brief's grades lift the lower sweep-and-reclaim at the plan's horizon. Over 3 bars every tercile of pierce depth is negative (-0.21 %, -0.18 %, -0.13 %), every tercile of volume ratio is negative (-0.18 %, -0.11 %, -0.27 %), and so is every tercile of close location (-0.09 % to -0.22 %). The rank slopes on volume and depth have |t| ≤ 0.3. Only over 6 bars does the distance closed back above the low turn slightly positive (t 1.99, slope 0.91 % across the rank).
- **F3:** The 1-bar fall after a lower sweep-and-reclaim sits in rising markets (-0.241 %, t -2.41, 2527 cases on 883 days) and choppy markets (-0.166 %, t -1.84). It is absent in falling markets (-0.005 %, t -0.08). It is negative in 15 of 18 windows, but its size is about half the 0.31 % cost of a trade.
- **F4:** The mirror case, a bar that pushes above the prior 24-hour high and closes beyond it, keeps going, and the move grows with each of the brief's own grades. Over 3 bars (12 hours) the mean excess is +0.28 % (t 2.24, 5646 cases on 1506 days). Rank slopes: how far the bar closed beyond the high, 2.02 % (t 3.94); depth of the push, 1.90 % (t 3.63); volume ratio, 1.72 % (t 3.16). The top terciles reach +0.96 % (depth, t 3.24) and +0.89 % (volume, t 3.04), against -0.20 % for the shallowest pushes. The top terciles clear the 0.31 % cost.
- **F5:** The upward breakout continuation is strongest in rising agitated markets (+0.46 %, t 2.31, 1052 cases on 489 days) and near zero in choppy markets (-0.24 % to -0.26 %). It is unstable by window: positive in 11 of 18 windows (w16 +1.72 %, w5 +1.24 %), but w1 is -0.51 % (t -2.30) and w18 is -0.52 % (t -2.04).
- **F6:** Upper sweeps that close back under the prior 24-hour high do revert over 6 bars (24 hours) only in calm markets: -0.37 %, t -2.18, 1626 cases. Rising calm is strongest at -0.77 % (t -2.82). Inside calm markets the volume grade runs against the brief. Thin and middle-volume sweeps fall (-0.64 %, t -2.76; -0.60 %, t -2.45) while heavy-volume ones rise (+0.26 %, t 1.00). Depth makes no difference (-0.39 % to -0.36 % across terciles).

## Ideas
- `133-04.c1_upper-breakout-close-continuation` (from F4, F5, F1): When a 4-hour bar pushes above the highest high of the coin's previous 24 hours and closes above it, the coin keeps rising over the next 12 hours, more the further the bar closed beyond that high.
- `133-04.c2_calm-thin-volume-upper-sweep-reversal` (from F6): In a calm market, when a 4-hour bar pushes above the highest high of the coin's previous 24 hours and closes back under it, the coin falls over the next 24 hours, more the lighter that bar's volume against the coin's average 4-hour volume over the past 5 days.
- `133-04.c3_rising-market-lower-reclaim-fades` (from F1, F2, F3): In a rising market, when a 4-hour bar pushes below the lowest low of the coin's previous 24 hours and closes back above it, the coin falls over the next 4 hours, more the further the bar closed back above that low.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
