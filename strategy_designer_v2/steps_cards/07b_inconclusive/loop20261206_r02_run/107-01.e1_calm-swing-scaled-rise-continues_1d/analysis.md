---
line: 7.b inconclusive
backtest: 107-01.e1_calm-swing-scaled-rise-continues_1d
idea tested: 107-01.e1_calm-swing-scaled-rise-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2210 USD
---
## Findings
- **F1:** The tested result points the way the idea predicts but stops just short of the bar. The 10-day excess-return slope on the forecast is +0.00485 with a date-clustered t of 1.97 on 185 grid cases over 97 dates, where t ≥ 2 confirms. On the explore half alone the same slope is +0.00463 with t 1.54 on 99 cases and 63 dates.
- **F2:** The effect is weak per case rather than absent. The unusual move is +1.24 % per case, 0.071 of the coin's usual 10-day move of 16.91 %, with t 0.83 over 185 days. The total move is +2.94 %, 9.3 times the 0.32 % cost of a trade. The forecast and the 10-day excess return correlate at only 0.15.
- **F3:** The gain is graded but sits mostly in the largest forecasts. By forecast quartile, mean 10-day excess returns are -2.2 %, +2.5 %, +1.9 % and +9.0 % at mean forecasts of 2.0, 6.9, 14.1 and 20.0. Raw returns follow the same order: +0.9 %, +5.8 %, +5.1 % and +12.1 %. Each quartile holds about 25 cases.
- **F4:** The sign holds at every horizon, but each is short on cases. Slope t is 1.86 at 5 days (198 cases), 1.54 at 10 days (99 cases) and 1.38 at 20 days (48 cases).
- **F5:** The rising-calm regime is rare, about 11 % of coin-days with 1,382 regime days in all, so few coins contribute cases. On the explore half, BTC (35 cases, slope t 0.09) and ETH (30 cases, t 0.66) supply most of them, and five coins have 9 cases or fewer.
- **F6:** The slope is positive in every year with enough cases: 2016 t 0.64 (21 cases), 2019 t 0.05 (14), 2020 t 2.00 (34) and 2021 t 0.56 (20). So the result is short of the bar for lack of cases, not because some periods reverse.

## Ideas
- `107-01.e1.b1_swing-scaled-rise-more-coins` (from F1, F2, F5, F6): In a rising, calm market, the larger a coin's 20-day rise measured in units of its own daily swing over the last 60 days, the more the coin rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
