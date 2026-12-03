---
line: 7.b inconclusive
backtest: 103-01.g1.b2.d1_wide-down-day-lifts_1d
idea tested: 103-01.g1.b2.d1_wide-down-day-lifts
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3406 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: the slope of excess 3-day return on the forecast is +0.0011 with a clustered t of 1.20 over 251 days and 432 cases, and the forecast-weighted mean excess return is positive (+0.068 %). The idea's unusual move is +0.14 % per case (t 0.34, 476 days), 0.012 of a usual 8.36 % move.
- **F2:** The cases are too few to show a grading this small. In the explore half only 5 of the 12 coins ran (BCH, ETH, XMR, XRP, ZEC), and the choppy calm regime is 13 % of the coins' days. That leaves 70 independent 3-day cases on down days in choppy calm, 15 to 17 per coin, and 37 of them in one window (w18).
- **F3:** The grading points the idea's way wherever enough cases exist. On down days the slope of excess return on the range multiple is positive at every horizon: 1 day (t 2.25, 219 cases), 3 days (t 0.94, 70), 5 days (t 2.46, 53) and 10 days (t 0.15, 25).
- **F4:** The 3-day excess return rises across range-multiple quartiles of down days. The two narrowest quartiles return −1.19 % and −2.64 %, and the two widest +0.77 % and +1.29 %, with 17 to 18 cases each.
- **F5:** The effect is not confined to one coin, only too thin per coin. The 3-day slope on down days is positive for all four coins with enough cases: BCH +0.007 (t 0.37), ETH +0.056 (t 1.32), XMR +0.009 (t 0.13) and XRP +0.011 (t 0.63).
- **F6:** The more data is available among coins the test did not use. BTC, LTC, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, NEAR, SUI, TAO and ONDO have daily bars across the folds, and each adds its own choppy calm periods.

## Ideas
- `103-01.g1.b2.d1.b1_wide-down-day-more-coins` (from F1, F2, F3, F4, F5, F6): In a choppy, calm market, on a day that closed lower, the larger the day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, the larger the coin's rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
