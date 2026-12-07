---
line: 7.b inconclusive
backtest: 107-03.e1_smooth-rise-beats-noise_1d
idea tested: 107-03.e1_smooth-rise-beats-noise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2431 USD
---
## Findings
- **F1:** The test's main measure points the way the idea predicts but falls short of the bar. The slope is +0.00157 with a day-clustered t of 1.78, on 610 rising-calm grid cases, 375 of them with a forecast above 0, over 269 days. The supporting check passes: Sharpe minus holding's Sharpe is +0.36.
- **F2:** On the explore half, the idea's ratio (20-day return over 20-day swing) predicts the next move's excess return at every horizon from 1 to 10 days. The slopes are +0.0028 (t 1.39, 1,204 cases) at 1 day, +0.024 (t 2.16, 231 cases) at 5 days and +0.048 (t 2.23, 114 cases) at 10 days. The forecast itself does the same, with t between 2.40 and 2.91 from 1 to 10 days. So the effect is consistent in sign but measured on few independent cases.
- **F3:** The 5-day effect is graded at its ends. The lowest ratio quintile averages -3.0 % against the coin's drift (n 47), the three middle quintiles +0.9 % to +1.7 % (n 46 each), and the highest quintile +4.8 % (n 46). At 10 days the lowest quintile is -6.4 % and the highest +8.9 % (n 23 each).
- **F4:** The effect is spread thinly rather than living in one place. The 5-day slope is positive on 5 of the 6 coins with enough cases: BTC t 1.31 (76 cases), ETH t 1.28 (71), LTC t 1.37 (22), XRP t 1.26 (19) and ZEC t 0.13 (21). BCH is slightly negative, t -0.38 (12). Every coin falls short of significance on its own.
- **F5:** The years show the same pattern as the coins: 2016 has t +0.87 (48 cases), 2020 t +1.27 (74) and 2021 t +0.68 (49). 2017 (t -0.10) and 2019 (t -0.43) are flat. So no single period carries the result.
- **F6:** Only 11 % of the coins' days are in rising calm. Most coins in the test ran in few windows: ALGO in 1, DOGE in 2, BCH and XRP in 9. About half the listed coins never ran at all. This leaves the regime's grid thin, and the unused coins on the available data are a direct source of more cases.
- **F7:** The brief's own measure, the share of up days, adds nothing once the size of the rise is held equal. Its slope residualised on the 20-day return has t 0.20 at 5 days, 0.38 at 10 days and 0.10 at 20 days. The predictive part is the return scaled by noise, as the tested idea states it.
- **F8:** The idea's size on its cases is small. The unusual move is -0.24 % per case (t -0.30, 258 days), against a usual 5-day move of 11.92 %. The total move of +0.64 % is 2.0 times the 0.32 % cost of a trade. The book pays mostly on the regime's drift, and the graded slope is still too faint on this sample to show clearly.

## Ideas
- `107-03.e1.b1_smooth-rise-more-coins` (from F1, F2, F3, F4, F5, F6): In a rising, calm market, the larger a coin's 20-day return relative to the size of its daily swings over those 20 days, the more the coin rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
