---
line: 7.b inconclusive
backtest: 103-02.d2.b1_wide-day-near-high-more-coins_1d
idea tested: 103-02.d2.b1_wide-day-near-high-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3819 USD
---
## Findings
- **F1:** Within the rising-agitated cases, the day's width carries no rise at any horizon. Its slope t on the 5-day excess return is -0.66, -0.40, +0.72, -0.94, -1.23 and -0.09 at 1, 2, 3, 5, 7 and 10 days (1,514 to 145 cases). Ranked within each coin it is +0.30, -0.29, +0.12, -1.14 and -0.43 at 1, 2, 3, 5 and 10 days.
- **F2:** Wide days are followed by less rise than narrow days, the opposite of the brief. At 5 days the widest fifth averages -1.69 % excess against +1.30 % for the narrowest fifth (60 cases each). Within each coin, the top-minus-bottom fifth is -2.35 % (Welch t -1.00, 297 cases), and it is negative at 1, 2 and 10 days as well (-0.33 %, -0.80 %, -2.28 %).
- **F3:** What pulls the tested forecast toward its t of 1.89 is the nearness to the 20-day high, not the width. Nearness alone has a slope t of +2.04, +2.59, +2.24, +1.80 and +2.01 at 1, 2, 3, 5 and 10 days. The nearest third averages +2.51 % excess over 5 days against -0.52 % for the farthest third (99 cases each).
- **F4:** The nearness effect sits on the narrow days, not the wide ones. Among the nearest third, narrow days average +3.85 % (64 cases) and wide days +0.05 % (35 cases). Among wide days, the three nearness thirds give -0.05 %, -1.40 % and +0.05 %, with no gradient.
- **F5:** Splitting by the day's direction does not rescue the width. Its slope t is -1.98 on up days (136 cases) and +0.07 on down days (161 cases); within each coin it is -1.97 and -0.06 at 5 days.
- **F6:** Nothing in the data points to a missing horizon or subgroup where the width works.
- **F7:** The step-5 size shows the move itself is negligible. The unusual move is +0.13 % per 5-day case, with t 0.17 over 372 days, or 0.030 of a usual move. That is 0.4 times the 0.33 % cost of a trade.
- **F8:** More data would not settle this. The tested idea already ran on all 19 coins over folds A to D, the whole of the daily data available.

## Ideas
- No ideas: the theme's effect is not in the data. A wide day in a rising agitated market is followed by no more rise than a narrow day, and if anything less: the width's slope t is between -1.23 and +0.72 at every horizon from 1 to 10 days, and the widest fifth trails the narrowest by about 3 % over 5 days (F1, F2, F5, F6). The near-significant result of the tested idea comes only from the nearness to the 20-day high, on narrow days, which is off the theme (F3, F4).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
