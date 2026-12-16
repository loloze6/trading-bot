---
line: 7.e profitable but not proven
backtest: 133-03.e2.e2_up-volume-excess-over-up-days_1d
idea tested: 133-03.e2.e2_up-volume-excess-over-up-days
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4363 USD
---
## Findings
- **F1:** On the 801 regime days of the explore half, the book earns 41.0 bps a day: 16.9 bps comes from the market's own rise (the position held times the coin's mean daily return), and 24.1 bps is timing, with a t of 2.36. The book is not just riding the rising calm drift: its Sharpe there is 2.69 against 2.64 for holding.
- **F2:** The gain is concentrated. BTC (459 regime bars, summed book return 1.74) and ETH (435 bars, 2.07) carry 3.82 of the 5.04 total, while DOGE loses (-0.12) and BCH is flat (0.007). Of the 271 trades, the top 10 carry 1764 of 3781 summed net percent, with 67 % of trades winning.
- **F3:** The plan's 10-day horizon is where the 10-day lean shows least. On the in-regime grid, positive-forecast cases beat zero-forecast cases at 1 day (Welch t 2.00, 580 vs 683 cases) and at 3 days (t 2.04, 197 vs 217). At 10 days the gap shrinks to t 0.58 (51 vs 70 cases), and the raw-ratio quintiles at 10 days are not monotone: excess +4.7 %, -7.9 %, +5.6 %, -0.2 %, +8.7 %.
- **F4:** A slower lean holds at every horizon. Here the lean is the log of mean up-day volume over mean down-day volume across the last 20 days, standardised against its own past 60 days. Its day-clustered t on the in-regime excess return is 2.36 at 1 day (577 days), 2.19 at 3 days (186 days), 2.41 at 5 days (108 days) and 2.41 at 10 days (52 days). The 10-day lean (z10) stays under 2 at every horizon (1.82, 1.52, 1.12, 0.81).
- **F5:** The 20-day lean is not the coin's recent path in disguise. With the prior 20-day return added, its t stays at 2.14 (1 day), 2.01 (3 days), 2.36 (5 days) and 2.04 (10 days); the prior return alone reaches only t 0.75 to 1.30. By contrast, the unstandardised 10-day ratio (lr10, the same quantity before the 60-day standardisation) falls from t 2.53 to 1.77 at 1 day and from 2.10 to 1.40 at 3 days once the prior 20-day return is added.
- **F6:** The lean lives in rising calm only. The 3-day slope of the standardised 10-day lean is negative in rising agitated (t -1.25, 481 cases), flat in falling (t -0.31, 665) and weakly positive in choppy (t 1.32, 394). In rising calm, its 3-day Spearman correlation is positive in 2016, 2019 and 2021 (0.06, 0.25, 0.22), flat in 2020 (0.00) and negative in 2017 (-0.14).

## Ideas
- `133-03.e2.e2.e1_twenty-day-volume-lean` (from F1, F3, F4, F5, F6): In a rising calm market, the more a coin's mean volume on up days over its last 20 days exceeds its mean volume on down days, compared with how that lean usually stands over its past two months, the more its price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
