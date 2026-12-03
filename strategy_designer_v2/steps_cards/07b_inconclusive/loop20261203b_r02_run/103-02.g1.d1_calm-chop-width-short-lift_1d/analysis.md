---
line: 7.b inconclusive
backtest: 103-02.g1.d1_calm-chop-width-short-lift_1d
idea tested: 103-02.g1.d1_calm-chop-width-short-lift
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.3863 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar. The forecast-weighted mean 2-day excess is +0.88 % with t 1.74 on 651 cells over 360 days, and the size is only +0.21 % per case (t 0.62, strength 0.024).
- **F2:** The grading the idea claims is present in choppy calm. At 2 days, the mean excess rises across range-excess quartiles: −2.38 % (t −2.20, 56 cases), −0.36 %, +0.63 %, then +1.44 % (t 1.25, 56 cases). The Spearman correlation of range excess with the 2-day excess is 0.20 (p 0.003), and at 5 days it is 0.27 (p 0.011).
- **F3:** The contrast is carried as much by the narrow days as by the wide ones. On the explore grid, zero-forecast cells average −1.49 % over 2 days (t −2.27, 147 cases), while positive-forecast cells average +1.13 % (t 1.50, 131 cases).
- **F4:** The effect is mixed across coins, which drowns it on this small sample:
- **F5:** The effect is mixed across years too: 2018 +3.36 % (t 1.94), 2019 −2.15 % (t −1.23), 2020 +2.26 % (t 1.73) and 2021 +0.83 % (t 0.75).
- **F6:** Only 5 of the brief's coins ran on the explore half, and choppy calm is just 13 % of the coins' days. Many more coins with daily bars are available across folds A to D, so the same idea can be measured on far more cases.

## Ideas
- `103-02.g1.d1.b1_wide-day-lift-more-coins` (from F1, F2, F4, F6): In a choppy, calm market, the next 2 days' return grows with how much wider the day's high-to-low range is than the coin's average daily range of the past 20 days, whichever way the day closed; the widest days come before the strongest 2 days and an ordinary or narrow day before none of that rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
