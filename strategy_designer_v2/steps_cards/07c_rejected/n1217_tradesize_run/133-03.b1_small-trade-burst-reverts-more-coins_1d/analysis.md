---
line: 7.c no effect
backtest: 133-03.b1_small-trade-burst-reverts-more-coins_1d
idea tested: 133-03.b1_small-trade-burst-reverts-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5341 USD
---
## Findings
- **F1:** The test pooled two opposite effects. After a small-trade burst on a down day, the next 2 days rebounded, with a continuation of -1.83 % against the coin's drift (t -2.18, 245 cases), a total move of +2.44 % in the rebound's direction. After a small-trade burst on an up day, the next 2 days kept going, with a continuation of +0.55 % (t +0.63, 302 cases). Pooled over both sides the burst showed only -0.51 % (t -0.89, 548 cases), which matches the test's "no effect".
- **F2:** On down days the rebound after a burst is graded by the burst's strength (count jump × size drop × |move|). At 2 days, the weakest tercile continued +1.05 % (t +1.15, 82 cases), the middle tercile reversed -2.66 % (t -1.96, 81 cases) and the strongest reversed -3.88 % (t -2.57, 82 cases). At 3 days the same ladder runs from +2.91 % to -5.13 % (t -2.06).
- **F3:** The trade-count jump alone carries most of the grading on down days. At 2 days the top count-jump tercile of down-day bursts reversed -4.99 % (t -3.00, 82 cases). Over all down days, the top count tercile with the lowest size tercile reversed -2.38 % (t -2.08, 129 cases). The bottom count tercile continued +1.76 % (t +1.90, 147 cases).
- **F4:** The down-day rebound is absent in falling markets. It shows in rising markets (-3.62 %, t -2.34, 92 cases) and in choppy markets (-3.19 %, t -2.00, 45 cases), but not in falling markets (+0.05 %, t +0.06, 92 cases).
- **F5:** The down-day rebound is spread over coins and years but not universal.
- **F6:** Up-day small-trade bursts lean toward continuation, not a giveback, but none of these results is significant. The continuation is +2.87 % at 3 days (t +1.49, 201 cases) and +7.64 % at 5 days (t +1.64, 105 cases). Ordinary up days without a burst drift slightly back (-0.34 % at 1 day, t -1.65, 2023 cases).
- **F7:** The rebound after a down-day burst is larger than the cost of a trade. Its total move of +2.44 % per case at 2 days (+4.5 % in the strongest tercile) is about 7 to 13 times the 0.34 % cost. The two sides pooled moved only +0.30 % per case, 0.9 times the cost.

## Ideas
- `133-03.b1.c1_small-trade-selloff-rebounds` (from F1, F2, F3, F5, F7): A coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is partly given back over the next 2 days. The bigger the jump in trade count together with the drop in average trade size and the size of the fall, the larger the rebound.
- `133-03.b1.c2_uptrend-small-trade-dip-rebounds` (from F2, F4): In a rising market, a coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is partly given back over the next 2 days. The bigger the trade-count jump and size drop, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
