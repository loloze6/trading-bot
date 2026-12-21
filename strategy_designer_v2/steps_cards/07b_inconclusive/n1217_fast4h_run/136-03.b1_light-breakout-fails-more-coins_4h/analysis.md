---
line: 7.b inconclusive
backtest: 136-03.b1_light-breakout-fails-more-coins_4h
idea tested: 136-03.b1_light-breakout-fails-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2565 USD
---
## Findings
- **F1:** Across all closes above the prior 24-hour high (one case per 3-bar cell, explore half), the 3-bar move falls steadily with the bar's volume against its prior 30-bar mean, the reverse of the test's light-volume side: short-signed unusual moves by volume-ratio octile go +0.28 % (t 1.63, median ratio 0.33), +0.14 %, +0.09 %, -0.00 %, -0.06 %, -0.22 %, -0.76 % (t -3.19) and -1.44 % (t -2.14, median ratio 4.56), with 675–682 cases and 435–500 days per octile.
- **F2:** Heavy-volume breakouts (ratio ≥ 1) carry the clear effect: 3450 cases on 1211 days, short-signed unusual move -0.47 % (t -2.69), so the price rises 0.47 % above drift over 12 hours. In the two heaviest octiles the rise is 0.76 % and 1.44 % per case, 2.5 to 4.6 times the 0.31 % cost of a trade. The light side's +0.15 % is 0.5 times that cost.
- **F3:** On light-volume breakouts (1973 cases, 904 days) the fall is clearest within 4 to 8 hours rather than the tested 12 hours. Short-signed unusual move: +0.20 % at 1 bar (t 3.13), +0.26 % at 2 bars (t 2.52), +0.15 % at 3 bars (t 1.20), +0.38 % at 6 bars (t 1.97), +0.32 % at 12 bars (t 1.15). The test measured the light side at a horizon where it fades into noise.
- **F4:** The light-side effect is not concentrated in one regime, coin or year, so there is no regime to narrow to:
- **F5:** The test already used every coin and every fold in the data, so no more data is available for the unchanged idea. Even at its best horizon (4 hours, +0.20 %), the light-side move per case is below the 0.31 % cost of a trade, which matches the book's Sharpe of -1.07.

## Ideas
- `136-03.b1.b1_breakout-volume-grades-follow-through` (from F1, F2): After a 4-hour bar closes above the highest high of the prior 24 hours, the price over the next 12 hours rises more the heavier that bar's volume is against the coin's average 4-hour volume of the past 5 days, from a small fall after the lightest bars to a rise after the heaviest.
- `136-03.b1.b2_heavy-breakout-keeps-rising` (from F1, F2): After a 4-hour bar closes above the highest high of the prior 24 hours on volume above the coin's average 4-hour volume of the past 5 days, the price rises over the next 12 hours, more the heavier that volume is against usual.
- `136-03.b1.b3_light-breakout-fails-fast` (from F3, F4, F5): After a 4-hour bar closes above the highest high of the prior 24 hours on volume below the coin's average 4-hour volume of the past 5 days, the price falls over the next 4 hours, more the lighter that volume is against usual.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
