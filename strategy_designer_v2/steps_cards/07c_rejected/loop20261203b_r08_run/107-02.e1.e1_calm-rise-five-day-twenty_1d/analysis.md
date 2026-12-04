---
line: 7.c no effect
backtest: 107-02.e1.e1_calm-rise-five-day-twenty_1d
idea tested: 107-02.e1.e1_calm-rise-five-day-twenty
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3979 USD
---
## Findings
- **F1:** The tested forecast shows no effect: the slope of the 20-day excess return on the recorded forecast is -3.2e-05 (day-clustered t -0.006, 124 cases on 58 days). Per signal case the unusual move is -3.46 % (t -1.57, 111 days) and the total move is -0.53 %, against a trade cost of 0.31 %.
- **F2:** The plain 5-day percent return does rank what follows in rising calm, but only over the longer horizons. Its Spearman correlation with the excess return is 0.49 over 10 days (60 cases, 38 days) and 0.56 over 20 days (31 cases, 21 days), against 0.05, 0.06 and 0.05 over 1, 3 and 5 days.
- **F3:** The gradient is carried mostly by the weak weeks, which the tested forecast flattened to zero, and by rescaling each rise against its own past 60 values. Over 10 days, the lowest 5-day-return quartile (mean -12.5 %) has an excess of -11.2 % (t -3.17, 13 cases) and the highest quartile (mean +8.4 %) +11.2 % (t 1.45, 13 cases). Over 20 days the lowest quartile has -22.8 % (t -2.14, 6 cases).
- **F4:** The 10-day return ranking holds across coins and years. Its correlation is positive in ETH (0.28, 31 cases), XMR (0.31, 11) and XRP (0.73, 11), and in every year: 0.43 in 2019 (11), 0.56 in 2020 (31) and 0.40 in 2021 (18).
- **F5:** The brief's own footprint, the share of up days, carries a weaker gradient. The 10-day up-day share correlates with the excess return at 0.12, 0.31 and 0.26 over 5, 10 and 20 days. Over 10 days its top quartile of the 20-day share gives +9.3 % excess against -0.5 % for its bottom quartile. With the 20-day return held fixed, however, the 20-day share's t is only 0.16 over 10 days and 1.07 over 20 days, so steadiness adds little beyond the size of the trend.
- **F6:** Rising calm as a whole did worse than the coins' normal drift. Its 10-day excess is -1.19 % (60 cases, t -0.45) against +0.15 % outside it (471 cases), and its 20-day excess is -2.22 % (31 cases).

## Ideas
- `107-02.e1.e1.c1_calm-rise-five-day-ten` (from F2, F3, F4): In a rising, calm market, the larger a coin's rise over the last 5 days in plain percentage terms (a fall counting as the smallest rise), the more it rises over the next 10 days.
- `107-02.e1.e1.c2_calm-steady-up-day-share` (from F5): In a rising, calm market, the higher the share of up days in a coin's last 10 days, the more it rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
