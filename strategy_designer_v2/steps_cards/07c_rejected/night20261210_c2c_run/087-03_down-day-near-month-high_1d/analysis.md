---
line: 7.c no effect
backtest: 087-03_down-day-near-month-high_1d
idea tested: 087-03_down-day-near-month-high
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2417 USD
---
## Findings
- **F1:** On every non-overlapping 3-day grid bar in falling agitated, the coin rose beyond its normal drift instead of falling: +1.63 % (t 1.90 with the cases of one day taken together, 104 cases, 50 days). The step-5 verdict agrees: an unusual move of -0.42 % in the short's direction (t -0.78, 604 cases), and the book's Sharpe was -0.72.
- **F2:** Nearness to the 30-day closing high does not grade the next 3 days. The slope of the drift-adjusted return on proximity has t -0.49 on down days (45 cases) and t -1.08 on all days (104 cases). On down days the nearest tercile ended +0.28 % against +0.81 % for the farthest, both above drift (10 and 17 cases).
- **F3:** The rise comes after up days, not down days. Over 3 days, up days were followed by +2.60 % beyond drift (t 2.45, 59 cases, 31 days) and down days by +0.36 % (t 0.28, 45 cases). At 5 days the figures were +4.86 % (t 2.21) against +0.51 % (t 0.16).
- **F4:** The rise above drift shows everywhere the regime occurred, at 3 days:
- **F5:** The rise grows with the prior 5-day return. From the lowest to the highest quartile of the prior 5-day return, the next 3 days went +0.18 %, +1.90 %, +1.79 %, +2.65 % beyond drift. The day's own move behaves the same way: +0.40 % after the largest falls, +1.72 % to +3.69 % after rises. This is momentum after strength, the reverse of a fade.
- **F6:** The short's total move per case (-0.78 %) points against it, at -2.5 times the 0.31 % cost of a trade. Every horizon tested (1, 3, 5 and 10 days) and both up and down days show a positive mean move beyond drift, from +0.36 % to +6.15 %. No horizon or side carries a short edge.

## Ideas
- No ideas: In falling agitated markets the coins rose after closes near their month's high, on both up and down days, at every horizon, on every coin and in every window (F1–F6). What the market did instead is a long-side continuation, outside this research's short-only box. On the short side, the theme's effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
