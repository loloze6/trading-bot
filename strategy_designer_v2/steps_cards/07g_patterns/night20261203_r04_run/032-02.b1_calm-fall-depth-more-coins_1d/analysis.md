---
line: 7.g patterns
backtest: 032-02.b1_calm-fall-depth-more-coins_1d
idea tested: 032-02.b1_calm-fall-depth-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4236 USD
---
## Findings
- **F1:** In falling calm markets, the unusual 3-day return gets more negative the longer the coin has been in the regime. On the 0-offset grid, the quartile of days 56 to 108 in the regime averages -2.81 % (t -3.0, 74 cases), against +0.55 % for days 0 to 10 (78 cases); the difference is -3.36 % (Welch t -3.01). Read as a graded slope with the cases of one day pooled, the effect is weaker: it is -1.05 % per standard deviation of regime age (t -1.62, 306 cases on 160 days).
- **F2:** The effect of regime age points the same way on all three non-overlapping grids. Spearman is -0.20, -0.18 and -0.13, and the day-clustered t is -1.62, -1.68 and -1.26. It keeps its sign, but weakens, when runs already under way at a window's start are dropped (t -1.09, 196 cases). So it is consistent but not separable from chance on its own.
- **F3:** A second measure of how long the decline has lasted agrees. Days since the coin's highest close of the past 60 days grade the unusual 3-day move from +0.21 % (0 to 30 days, 69 cases) to -2.46 % (52 to 59 days, 60 cases). The day-clustered t is -1.55, -1.11 and -0.99 on the three grids.
- **F4:** The book follows the same pattern by regime age, per coin-day:
- **F5:** The pattern by regime age is concentrated in 2018 to 2019 and is not stable across windows.
- **F6:** The tested idea's grading by depth does not show in the explore half. By depth quartile, the unusual 3-day move is:
- **F7:** The idea's size is far below the cost of a trade. Its total move is +0.11 % per case against a cost of 0.32 % per trade. Only late-regime cases have a move large enough to pay (-4.65 % unusual move at 60 to 80 days, t -3.73, 33 cases), so the lever is how old the decline is, not how deep it is.

## Ideas
- `032-02.b1.g1_aged-calm-decline-continues` (from F1, F2, F3, F4, F7): In a falling, calm market, the longer the coin has been in that calm decline, the more it falls over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
