---
line: 7.c no effect
backtest: 032-02.g1_calm-decline-fourteen-day-continuation_1d
idea tested: 032-02.g1_calm-decline-fourteen-day-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3958 USD
---
## Findings
- **F1:** The tested grading is absent at every horizon and every lookback. On the falling-calm grid, the day-clustered slope of excess return on the 14-day return has t 0.004 at 3 days (274 cases), t −0.14 at 1 day (839) and t 0.11 at 5 days (162). The 3-day excess by 14-day-return quintile is not monotonic: −1.49 % after the deepest falls, +0.04 % in the middle and −1.01 % after 14-day rises. The 30-day return grades nothing either: its quintiles run −0.82 %, −1.65 %, −0.95 %, −1.31 %, −0.76 %.
- **F2:** What the market did instead was fall in the regime regardless of the 14-day fall. The 3-day excess return (long-signed) is −0.62 % over all 306 falling-calm cases (t −1.17), but in raw terms the coins rose +0.25 % per 3 days. Holding the coin over all windows drifts higher still, so a short earns against holding but not in absolute terms, which is why step 6's book loses (Sharpe −0.06).
- **F3:** A shorter lookback does show continuation over a slightly longer horizon. The 3-day return predicts the 5-day excess with slope +0.30 (t 2.46, 175 cases), and the 1-day return does the same with slope +0.39 (t 1.98). At 3 days the 3-day return's slope is +0.09 (t 1.08), with the two lowest 3-day-return quintiles at −0.91 % and −2.30 % against +0.81 % in the fourth.
- **F4:** The continuation grows with how long the coin has been in the calm decline. The 3-day excess by days spent in falling calm runs +1.20 % after about 4 days (66 % of cases up), then −0.89 %, +0.67 % and −1.18 %, and reaches −2.92 % after about 81 days (36 % up). The clustered slope is −0.00037 per day (t −1.62, 306 cases) at 3 days and t −1.56 at 1 day (928 cases). The −2.92 % of the oldest periods is about 9 times the 0.32 % cost of a trade.
- **F5:** The effect is uneven across periods. The 3-day excess is −2.15 % in 2018 (137 cases) and −1.17 % in 2019 (73), but +2.98 % in 2020 (54) and +1.57 % in 2021 (23). By window it is −1.6 % to −2.5 % in w8, w9 and w12, and +1.6 % to +3.5 % in w13, w14 and w18. By coin it is negative in BTC (−0.85 %, 97 cases) and LTC (−1.22 %, 144), and positive in XMR (+0.35 %) and XRP (+2.04 %).

## Ideas
- `032-02.g1.c1_calm-decline-three-day-continuation` (from F3, F1): In a falling, calm market, the larger a coin's fall over the past 3 days, the more it falls over the next 5 days.
- `032-02.g1.c2_aged-calm-decline-keeps-falling` (from F4, F2): In a falling, calm market, the more days the coin has already spent in this calm decline, the more it falls over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
