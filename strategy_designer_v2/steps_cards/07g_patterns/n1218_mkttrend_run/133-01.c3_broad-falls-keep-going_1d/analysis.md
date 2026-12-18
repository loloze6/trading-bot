---
line: 7.g patterns
backtest: 133-01.c3_broad-falls-keep-going_1d
idea tested: 133-01.c3_broad-falls-keep-going
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4182 USD
---
## Findings
- **F1:** The coin's unusual 5-day move rises step by step with the run's 3-day breadth, from -3.53 % (t -1.74, 174 cases, 43 days) when the breadth is below -0.6, through -0.02 % (t -0.01, 110 days) near zero, to +1.53 % (t 0.85, 26 days) when it is above 0.6. The direction is continuation, but no bin reaches t 2, and the correlation with breadth is only 0.059.
- **F2:** The brief's laggard effect is absent. After broad 3-day moves (|breadth| ≥ 0.3), the coins that lagged the market most (top quartile of gap in the market's direction, 0.037 to 0.446) moved the market's way by only +0.51 % (t 0.44, 304 cases, 153 days). That is less than the coins that led it (+2.20 %, t 1.29, 179 days).
- **F3:** In the tested idea's own regime (breadth < 0), the unusual 5-day move has a different sign in different market regimes, and none is sure:
- **F4:** The market's own 3-day move, scaled by its usual swing, gives no ordered effect. By quintile the unusual 5-day move reads +0.33 %, -2.32 %, +1.83 %, +0.93 % and +2.84 %, and the largest |t| is 1.89.
- **F5:** Weekdays show no reliable effect. The unusual 5-day move by weekday runs from -2.30 % (Wednesday, t -1.84, 66 days) to +1.65 % (Sunday, t 0.65), with no |t| at 2.
- **F6:** The book loses in 13 of its 18 explore windows. Its mean daily return runs from -32.9 bps (w3) to +22.5 bps (w9), so no single window carries the loss.

## Ideas
- No ideas: Across breadth, the market's scaled move, the coin's own move, the laggard gap, the regimes and the weekdays, nothing stands out from chance once that many angles are counted. The strongest reading is broad-fall continuation (F1), at t -1.74, and the laggard catch-up the brief claims shows nowhere, being weakest exactly for the coins that lagged most (F2).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
