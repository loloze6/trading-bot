---
line: 7.a not observable
backtest: 122-03.a1.g1_calm-falling-persistent-selling_1d
idea tested: 122-03.a1.g1_calm-falling-persistent-selling
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3198 USD
---
## Findings
- **F1:** The idea was never traded, so it was not rare: on all 2,034 falling-calm bars the regime detector chose the slot `unknown`, while every other bar (8,683) went to `chop`. Even in that slot the forecast was non-zero on 0 of the 2,034 bars, the allocation was non-zero on 0 bars of any coin, and the component's debug column was never written. The config's default slot `unknown` is read as "no regime, hold no position", so the book was flat by construction, and step 5 counted 0 cases.
- **F2:** Rebuilt from the closes (a 20-day up-share minus 0.5, standardised over 60 values, below 0, in falling calm, on each window's 10-bar grid), the plan's situation gives 82 cases in the explore half (w1 to w18) alone. That is already above the plan's minimum of 30. By coin: LTC 22, ZEC 14, XRP 11, BTC 10, ETH 10, BCH 9, DOGE 4, ADA 2, TRX 0.
- **F3:** Falling calm covers 2,034 of 10,717 bars (19 %), but its cases cluster in time. By year: 2018 has 29, 2019 has 31, 2020 has 9, 2021 has 8, 2016 has 5 and 2017 has 0. About 73 % of the cases come from the 2018–2019 bear market, so the brief's "single collapse" objection can only be tested with more coins and later years.
- **F4:** Inside falling calm the standardised forecast is spread evenly around zero (1,485 bars; mean +0.002, sd 1.12, median -0.10, from -2.90 to +2.85). About half the regime's bars would carry a graded short, so the regime does not make the situation rare.
- **F5:** The outcome varies a lot from case to case. Over the 82 rebuilt cases the 10-day return has a mean of +0.29 % and an sd of 11.2 %, and the correlation between the short's size and the forward return is +0.06, leaning toward a rebound. With 82 cases the standard error of the mean is about 1.2 %, while a strength of 0.05 is a move of about 0.5 %. Telling that size from zero would need roughly 1,500+ cases, so more coins and the full period are needed, not just the plan's 30.

## Ideas
- `122-03.a1.g1.a1_calm-falling-persistent-selling-all-coins` (from F1, F2, F3, F5): In a falling, calm market, the larger the share of down days in a coin's past 20 days, the more it falls over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
