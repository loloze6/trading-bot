---
line: 7.b inconclusive
backtest: 133-01.c1.c1_broad-rises-carry-on_1d
idea tested: 133-01.c1.c1_broad-rises-carry-on
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6195 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but is short of the bar: the forecast-weighted mean excess 3-day return is +0.41 % with a day-grouped t of 1.08 over 4551 cases and 577 days. In this half of the data, cases with a positive forecast give +1.17 % with t 1.72 over 1657 grid cases on 330 days, so more independent days, not a different measure, are what is missing.
- **F2:** The effect is graded with the size of the broad rise. Over 3 days, broad-rise cases split by the rise against its usual swing earn -0.49 % in the lowest third (t -0.62, 96 days), +1.19 % in the middle third (t 1.71, 97 days) and +2.31 % in the highest third (t 2.62, 106 days).
- **F3:** The mirror side does not hold up. After broad falls the excess 3-day return is -0.68 % with t -1.38 over 257 days, so the long-only test measured the stronger side.
- **F4:** The effect varies from year to year, which drowns it on this sample. The forecast-weighted excess 3-day return is +3.61 % in 2017 (t 2.27) and +2.25 % in 2019 (t 2.26), but +0.07 % in 2016, +0.03 % in 2018 and -0.37 % in 2020, each on only 53 to 60 days.
- **F5:** The gain is the market carrying on, not the coin catching up on its own. The coin's 3-day return minus the coins' average forward move is only +0.05 % (t 0.94), while the coins' average forward move is +0.85 %. This matches step 5's size measure: the unusual move is -0.09 % (t -0.32) against a total move of +0.34 %, about 1.0 times the 0.32 % cost of a trade.
- **F6:** By trend regime, the excess is +1.69 % (t 2.05, 146 days) in a falling trend and +1.30 % (t 1.15, 239 days) in a rising one, against -0.17 % (t -0.18, 168 days) in a choppy one.

## Ideas
- `133-01.c1.c1.b1_broad-rises-carry-on-wider` (from F1, F2, F4): When the run's coins have risen together over the last 3 days, a coin keeps rising over the next 3 days, and the rise is larger the bigger the coins' average 3-day rise is against its usual 3-day swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
