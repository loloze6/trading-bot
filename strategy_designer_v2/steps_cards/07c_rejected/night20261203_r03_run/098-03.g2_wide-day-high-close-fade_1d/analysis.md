---
line: 7.c no effect
backtest: 098-03.g2_wide-day-high-close-fade_1d
idea tested: 098-03.g2_wide-day-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4142 USD
---
## Findings
- **F1:** In rising calm markets, the gradient sits on where the day closes in its range, not on how wide the day is: the excess return regressed on closeness to the high (1 = close at the high) has a slope of -3.78 % at 2 days (t -2.85, 458 cases, 268 days), -4.06 % at 3 days (t -2.24, 304 cases, 178 days) and -5.03 % at 4 days (t -2.02, 227 cases, 134 days).
- **F2:** The tested width gradient points the wrong way: among top-quarter closes, the slope of the 2-day excess return on the scaled range is +0.149 (t 0.31, 131 cases), and across all rising-calm days it is +0.439 (t 1.44, 396 cases). Narrow top-quarter closes give back -1.21 % over 2 days (t -1.85, 76) and -1.85 % over 3 days (t -2.04, 51), against only -0.35 % (t -0.61, 70) and -0.73 % (t -0.78, 43) for wide ones. The wide-range quintile is followed by +1.53 % over 2 days (t 2.23, 92).
- **F3:** The give-back by close location peaks at 3 days and is gone by 5. Top-quarter closes show an excess of -0.07 % at 1 day (t -0.27), -0.80 % at 2 days (t -1.82, 146), -1.34 % at 3 days (t -2.06, 94) and -0.30 % at 5 days (t -0.25). Bottom-quarter closes run the other way: +1.96 % at 2 days (t 1.91, 58).
- **F4:** The closeness slope at 2 days is negative on every coin and in every year with enough cases. By coin: BTC t -2.02 (182), ETH -1.58 (157), ZEC -3.85 (28), XMR -0.81 (54), ADA -0.44 (37). By year: 2016 -1.48, 2019 -0.50, 2020 -2.07, 2021 -1.90. At 3 days ETH is strongest (t -2.62, 105).
- **F5:** The day's body points the same way as the close location. The slope of the 3-day excess return on the close-minus-open share of the range is -1.85 % (t -2.03, 304 cases, 178 days). Among up days, a top-quarter close is followed by -0.59 % over 3 days (t -0.91, 80) and a third-quarter close by +2.99 % (t 1.95, 13).
- **F6:** The tested sizing measured an effect too small to pay. Its unusual move is -0.15 % per case (t -0.51, 445 days), half the 0.30 % cost of a trade, and the book's Sharpe is -1.344. The top-quarter close group, by contrast, moves -0.80 % over 2 days and -1.34 % over 3 days against holding, 2.7 to 4.5 times the cost. That group is not the stated idea's gradient and is not proven; it says only that the move is large enough to be worth testing.

## Ideas
- `098-03.g2.c1_calm-uptrend-high-close-fade` (from F1, F3, F4, F2, F6): In a rising, calm market, the nearer a day closes to its high within its range, the more the coin gives back over the next three days.
- `098-03.g2.c2_calm-uptrend-full-body-fade` (from F5, F1, F3): In a rising, calm market, the larger the share of a day's range by which the close sits above its open, the more the coin falls over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
