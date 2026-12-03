---
line: 7.a not observable
backtest: 096-01_close-near-mean-from-below_1d
idea tested: 096-01_close-near-mean-from-below
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5758 USD
---
## Findings
- **F1:** Inside the falling calm regime the forecast takes one value only: 936 of 936 in-regime bars on the explore half sit at -6.667 (1 distinct value). The step-5 split at the median of |forecast| therefore puts all 1,146 grid cases in the weaker half and 0 in the stronger half, against the plan's minimum of 30 per half.
- **F2:** The graded part of the forecast is always zero. The ma_dist component's value after its transforms is 0.000 on all 936 in-regime bars (mean 0, std 0), and its weighted contribution is 0. The constant offset alone supplies the forecast: -10 x 0.667 = -6.667 on every bar. The standardised distance below the 200-day mean is negated and then capped at 0 for the short-only side, and inside a falling regime that removes every value.
- **F3:** The raw distance from the 200-day mean does vary inside the regime: ma_dist's last_history_value runs from -64.8 to -0.31 over 936 bars (mean -26.6, std 16.0). The idea's situation, a close nearer to or farther below its mean, is present in the data; only the forecast fails to carry it.
- **F4:** Cases were not scarce. The explore half alone gives 181 grid cases on 5 coins: BTC 57, LTC 86, XMR 22, XRP 12, ADA 4. By year: 2016 11, 2018 81, 2019 42, 2020 33, 2021 14, and 2017 0. The full test gave 1,146 grid cases on 12 coins, above the plan's 60 cases on 3 coins.
- **F5:** Because the forecast is the same −6.667 everywhere, the book is a flat short on 99 % of the regime's days, with no grading at all. Its result is that of a constant short in calm downtrends: Sharpe −0.23, mean −1.51 bps per day in a position. Step 5's size of the idea (+1.65 % unusual move per case, t 1.15 over 92 days, 140 cases) measures that constant short, not the idea's grading.

## Ideas
- No ideas: The idea could not be observed because the config's short-only cap zeroes its graded component, which leaves 0 stronger-half cases; the data is not the cause. The plan needs 30 cases per half (60 in total) and the data already gave 1,146 grid cases on 12 coins. More coins, folds or another bar size (of the brief's coins only BTC, ADA, XMR, AAVE, DOGE, XRP, INJ and LTC are available) would still give 0 stronger-half cases until step 3 rebuilds the forecast so that closeness to the mean grades the short.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
