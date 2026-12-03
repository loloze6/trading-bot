---
line: 7.c no effect
backtest: 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation_1d
idea tested: 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4527 USD
---
## Findings
- **F1:** In the explore half, the tested measure points the idea's way but stays weak. On the in-regime rising-calm 10-day grid, the slope of the excess return on the swing-scaled 5-day move is +517 bps per unit (t 1.62, 78 cases). On the strategy's own forecast it is +30 bps per unit (t 1.24, 94 cases). The step-5 verdict over all windows is a size of -0.90 % per case (t -0.95, 330 cases), so the other half points the other way.
- **F2:** The whole effect sits on the rise side. Over 10 days, the slope on positive 5-day moves only is +1100 bps per unit (t 1.95, 40 cases), while on negative moves it is +398 bps (t 0.60, 38 cases). Over 20 days the positive-only slope is +1140 bps (t 2.77, 17 cases).
- **F3:** Only the largest rises carry on. The top quintile of the swing-scaled 5-day move (mean 1.70 usual swings) is followed by +11.0 % beyond drift over 10 days (t 1.77, 16 cases) and by +6.3 % over 5 days (t 2.11, 32 cases). The middle quintiles lie between -1.5 % and +2.2 % with |t| < 1.2.
- **F4:** Falls in a rising calm market do not continue. Short trades lost a mean -8.19 % net (median -6.53 %, 101 trades) while long trades made +7.19 % (228 trades). After the largest one-day swing-scaled falls (bottom quintile, -1.31 swings) the coin rose +2.7 % beyond drift over 3 days (t 2.03, 53 cases).
- **F5:** A 10-day rise measured in usual swings reads slightly better than the 5-day one. On positive values only, its slope over the next 5 days is +485 bps per unit (t 2.07, 103 cases). Its top quartile (1.79 swings) is followed by +5.1 % beyond drift over 5 days (t 2.01, 39 cases) and +9.9 % over 10 days (t 1.94, 20 cases).
- **F6:** The continuation is not stable across years or coins. The 10-day slope is +669 bps in 2020 (t 1.71, 41 cases) and -311 bps in 2021 (t -0.99, 19 cases). The slopes for BTC (t 0.52) and ETH (t 0.03) are near zero, and the high mean excess comes from few XRP and ZEC cases (+14.1 % and +7.8 %, 7 and 6 cases).

## Ideas
- `063-01.d2.e1.e1.e1.e1.c1_calm-uptrend-rise-only-continuation` (from F2, F3, F4, F1): In a rising, calm market, the larger a coin's rise over the last 5 days measured in its usual 5-day swings, the larger its rise over the next 10 days beyond its normal drift, only after a rise, the coin's falls being left aside.
- `063-01.d2.e1.e1.e1.e1.c2_calm-uptrend-two-week-rise-continues` (from F5, F2, F3): In a rising, calm market, the larger a coin's rise over the last 10 days measured in its usual 10-day swings, the larger its rise over the next 5 days beyond its normal drift.
- `063-01.d2.e1.e1.e1.e1.c3_calm-uptrend-big-down-day-rebound` (from F4): In a rising, calm market, the larger a coin's one-day fall measured in its usual daily swing, the larger its rise over the next 3 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
