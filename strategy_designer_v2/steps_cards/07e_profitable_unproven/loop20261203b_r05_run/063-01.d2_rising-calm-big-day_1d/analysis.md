---
line: 7.e profitable but not proven
backtest: 063-01.d2_rising-calm-big-day_1d
idea tested: 063-01.d2_rising-calm-big-day
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.5850 USD
---
## Findings
- **F1:** About 59 % of the book's gain comes from the market's own rise, not from the idea's timing: on the 967 rising-calm coin-days the book earns 0.443 % a day, of which 0.259 % is drift (position × the coin's mean daily return) and 0.181 % is timing, with the position long on 95 % of those days at a mean size of 0.88.
- **F2:** The gain sits in one period: windows w14 and w15 carry 4.24 of the 4.43 summed daily gain, 2020 holds 502 of the 967 regime coin-days, the 10 best days sum to 2.26 of a 4.23 total, and the 325 trades have a median net of +0.65 % against a mean of +8.28 %, with 5 trades summing 724 of 2,692 points.
- **F3:** The tested one-day situation is weak where the book trades. On the 5-day grid of regime bars, the slope of the excess 5-day return on the day's swing-scaled return has a day-clustered t of 1.94 (149 cases, 85 days), and only 1.40 on up days alone (77 cases, 56 days). Its whole effect is in the top quintile (+6.5 % excess, standard deviation 20 %), while the other four quintiles range from −2.2 % to +1.2 %. Step 5's size is +0.41 % per case (t 0.72) against a 0.29 % cost.
- **F4:** A multi-day rise scaled by the usual swing predicts continuation more steadily than the one-day rise, at least in BTC and ETH. On the 10-day grid, the 10-day excess return grows from −3.1 % in the bottom quartile of the 10-day scaled rise to +8.9 % in the top quartile (18 to 19 cases each). With the 5-day scaled rise above 0 and a 10-day horizon, the clustered t is 2.18 on all coins (39 cases, 26 days), 2.88 without XRP and 2.47 on BTC+ETH. With the 10-day scaled rise and a 10-day horizon, t is 2.46 without XRP and 5.26 on BTC+ETH (37 cases, 31 days). Without 2020 it falls to 0.84 and 1.51, because only 17 to 21 cases remain.
- **F5:** XRP inflates the slopes. Its 5-day-scaled slope at the 5-day horizon is 0.205 (t 6.9) on only 13 cases, against 0.014 for BTC (t 1.9), 0.006 for ETH, 0.009 for XMR and −0.045 for ZEC. Removing XRP cuts the pooled positive-only slope from 0.050 to 0.017.
- **F6:** Over a longer look-back the effect is gone. The 20-day scaled rise has no slope at the 5-day horizon (t 0.58 on all coins, −0.50 without XRP) or the 10-day horizon (t 0.74 on all coins, −0.05 without XRP). So the continuation belongs to the last one to two weeks, not to the month's trend.
- **F7:** The book earns where the recent 10-day rise is large. In the top quartile of the 10-day scaled rise it makes 1.56 % a day at a mean position of 1.30; in the bottom quartile it makes −0.01 % a day at 0.59. By time spent in the regime, it loses 0.21 % a day in the first 10 days of a rising-calm period and earns 1.19 % a day between days 10 and 30.

## Ideas
- `063-01.d2.e1_calm-rise-strong-week-continues` (from F3, F4, F6, F7): In a rising, calm market, the larger a coin's rise over the last 5 days against its usual daily swing (the standard deviation of its daily returns over the past 30 days, scaled to 5 days), the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
