---
line: 7.g patterns
backtest: 032-02.g1_calm-decline-fourteen-day-continuation_1d
idea tested: 032-02.g1_calm-decline-fourteen-day-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3796 USD
---
## Findings
- **F1:** The tested grading is absent. In falling calm bars on the 3-day grid, the 14-day return's quintiles are followed by excess 3-day returns of -1.49, -1.36, +0.04, -0.75 and -1.01 % (t of top minus bottom quintile 0.33, Spearman 0.032, 274 cases). The grading is no stronger than in the other regimes (Spearman 0.089, 1326 cases), and the 30-day return and the 30-day drawdown do no better (Spearman 0.002 and 0.058).
- **F2:** How many of the last five days closed up grades what follows in falling calm, step by step. Over all falling calm bars, the excess 3-day return is -4.83 % after 0 up days (24 bars), -1.27 % after 1 (167), -0.86 % after 2 (343), -0.08 % after 3 (253), +0.34 % after 4 (94) and +1.04 % after 5 (7). On the 3-day grid, top quintile minus bottom quintile gives t 2.47 (Spearman 0.112, 294 cases).
- **F3:** That grading holds with cases clustered by day on two of the three grid offsets, at +0.97 and +1.06 % per standard deviation of the up-day count (t 2.38 and 2.40, 294 and 301 cases). It fades on the third offset (+0.28 %, t 0.59, 293 cases). Against the 14 features and 7 weekdays looked at, it is the only pattern near the bar, and it is borderline, not decisive.
- **F4:** The day's range does not grade falling calm returns. The day-clustered slopes are -0.49, +0.05 and +0.36 % per standard deviation on the three offsets (t -1.02, 0.10, 0.67), and +0.28 % (t 0.63, 1524 cases) in the other regimes. The range relative to its 20-day median and to volatility gives nothing either (|t| ≤ 1.00).
- **F5:** The book's small gain against holding (short-signed excess +0.62 % per grid case, 306 cases) comes from three windows with falls, w8, w9 and w12, at -1.71, -2.53 and -1.60 % (203 cases). Windows w13, w14 and w18 rose 3.51, 1.93 and 1.57 % (77 cases). Weekday means swing from -2.55 % to +2.37 % on about 40 cases each, which is noise.

## Ideas
- `032-02.g1.g1_calm-decline-down-day-persistence` (from F2, F3, F1): In a falling, calm market, the fewer of a coin's last five daily closes were up days, the more the coin falls over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
