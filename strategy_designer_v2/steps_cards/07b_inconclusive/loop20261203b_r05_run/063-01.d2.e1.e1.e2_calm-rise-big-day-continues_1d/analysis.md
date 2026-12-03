---
line: 7.b inconclusive
backtest: 063-01.d2.e1.e1.e2_calm-rise-big-day-continues_1d
idea tested: 063-01.d2.e1.e1.e2_calm-rise-big-day-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3712 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts, but it is too thin to clear the bar: the slope of the 10-day unusual return on the forecast is +0.00133 with t 1.00, on 287 rising-calm grid bars, 142 of them with a forecast above 0; the size is +0.49 % per case (t 0.47 over 219 days, strength 0.007); and the explore record holds only 5 coins with rising-calm bars, which are 13 % of the coins' days.
- **F2:** The result depends on where the 10-day grid starts: across the 10 possible grid offsets, the slope's t on the forecast averages 1.07 and ranges from -1.47 to 2.94 (82 to 95 cases each), so one grid can land on either side of the bar by chance alone.
- **F3:** The continuation shows more clearly and more evenly at 5 days than at 10. Over all rising-calm up days (all bars, for information), the mean 5-day return beyond drift is -0.14 % for rises of 0 to 0.5 swings (156 days), -0.12 % for 0.5 to 1 (114), +2.62 % for 1 to 1.5 (68) and +6.22 % above 1.5 (69). At 10 days the same groups read +2.36 %, +1.59 %, +0.39 % and +9.46 %, which does not rise with the size of the day.
- **F4:** At 5 days the slope's t on the forecast averages 1.83 across the 5 grid offsets (from -0.76 to 3.81, about 183 cases each), against 1.07 at 10 days, so the shorter horizon carries more of the effect.
- **F5:** The effect is in the effect's own regime and absent elsewhere: on the 10-day grid the slope of the forward return on the day's scaled move has t 2.79 in rising calm (73 cases), against 0.10 in rising agitated (103), -0.44 in falling calm and 0.01 in choppy calm.
- **F6:** The effect is uneven across coins and years. At 5 days its t is 0.20 on BTC (59 cases), 1.78 on ETH, 1.77 on XMR, 3.06 on XRP and 2.51 on ZEC. By year, it is 2.59 in 2020 (80 cases), 2.16 in 2021 and 0.14 in 2016. So it rests on few periods and few smaller coins, which is a reason for more coins rather than fewer.

## Ideas
- `063-01.d2.e1.e1.e2.b1_calm-rise-big-day-more-coins` (from F1, F2, F6): In a rising, calm market, the larger a coin's one-day rise against its usual daily swing (the standard deviation of its daily returns over the past 30 days), the larger its rise over the next 10 days beyond the coin's normal drift.
- `063-01.d2.e1.e1.e2.b2_calm-rise-big-day-five-days` (from F3, F4, F5): In a rising, calm market, the larger a coin's one-day rise against its usual daily swing (the standard deviation of its daily returns over the past 30 days), the larger its rise over the next 5 days beyond the coin's normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
