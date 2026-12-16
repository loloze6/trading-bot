---
line: 7.g patterns
backtest: 131-03_calm-uptrend-raw-down-day-continues_1d
idea tested: 131-03_calm-uptrend-raw-down-day-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4014 USD
---
## Findings
- **F1:** In rising calm grid cases, how far the close sits below its 20-day high grades the next 7 days' move against the coin's normal drift. The OLS t is 3.06 on 121 cases and the Spearman is 0.307. By tercile the move is -3.66 % for the deepest third, -0.13 % for the middle and +6.01 % for the nearest to the high. With the cases of one day taken together the t is 2.52, over 69 days.
- **F2:** The F1 relation holds on every 7-day grid offset, with t from 1.74 to 3.06 on 109 to 121 cases. It also holds for a 10-day high (t 2.44) and a 40-day high (t 3.10). It weakens at 3 days (t 2.04 to 2.07 on 243 to 318 cases) and at 14 days (t 2.08 to 2.13 on 45 to 60 cases).
- **F3:** F1 is not stable across years. On the 7-day grid the Spearman is 0.41 in 2020 (49 cases) but -0.14 in 2016 (23 cases), 0.05 in 2019 (19 cases) and -0.16 in 2021 (30 cases). Among coins, ADA points the other way (-0.30 on 9 cases).
- **F4:** The tested book follows the F1 split, not its own signal. Its bar gain in rising calm is +29.0 bps on bars in the deepest tercile below the 20-day high (288 bars), -38.9 bps in the middle (287) and -67.5 bps nearest the high (288). Its Sharpe is -0.89 and its yearly return -51.1 % over 3.96 years.
- **F5:** The tested idea's own situation, the raw one-day return, does not grade the next 7 days in rising calm. The OLS t is 1.02 on 142 grid cases, and the quintile means do not order (-3.33, +3.44, +0.63, -2.56, +7.23 %). Step 5's size is an unusual move of -0.12 % per case (t -0.19, 294 days), below the 0.30 % cost of a trade.
- **F6:** None of the other angles stands out in rising calm on the 7-day grid (all |t| under 2):

## Ideas
- No ideas: The one pattern that stands out (F1, F2) is the short leg of the nearness-to-high and range-position ideas the regime map already holds in rising calm short (034-01, 035-01.b1, 058-02.b1.b2.b1.b2.b1). It is also unstable across years (F3), and the brief's own raw-day-return effect is not in the data (F5); I looked at 11 bar features, 3 horizons, 3 lookbacks, 7 grid offsets, weekdays, coins, years and the book's gain by depth below the recent high (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
