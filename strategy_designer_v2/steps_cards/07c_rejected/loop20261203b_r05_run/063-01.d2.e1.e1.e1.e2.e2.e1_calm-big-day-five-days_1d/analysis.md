---
line: 7.c no effect
backtest: 063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days_1d
idea tested: 063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3975 USD
---
## Findings
- **F1:** At the plan's 5-day horizon, up days in rising calm markets show no reliable continuation: the unusual move is +0.41 % per case with t 0.73 over 370 days, and on the five possible 5-day grids it ranges from -0.21 % to +2.99 % with t from -0.18 to 1.83 (79 to 99 cases each).
- **F2:** Small and medium rises are followed by nothing or a give-back. Rises of 0 to 1 usual swing have an unusual 5-day move of -0.13 % and 0.00 % (39 and 20 cases). At 2 days, rises of 0.5 to 1.5 swings have -1.30 % with t -2.42 (96 cases, 74 days). At 3 days the slope of the unusual move on the day's scaled move is negative (-0.0075, corr -0.12, 261 cases).
- **F3:** The other side of the day's move carries a graded rebound over 1 to 3 days. After falls of 1.5 swings or more, the coin's unusual move is +0.91 % over 1 day (t 1.96, 43 cases) and +2.43 % over 3 days (t 2.47, 17 cases on 13 days). After falls of 0.5 to 1.5 swings it is +2.44 % over 3 days (t 1.33, 45 cases) and +1.35 % over 2 days (t 1.33, 75 cases). By 5 days the rebound is gone: after the largest falls it is -5.3 %, on only 6 cases.
- **F4:** The continuation that does show belongs to large rises and to the longer 10-day horizon. Over 5 days, rises above 1 swing gave +4.4 % (t 2.03, 9 cases), +15.1 % (6 cases) and +12.9 % (7 cases) by size. Over 10 days, 9 of the 10 grids give a positive unusual move (+1.6 % to +7.0 %, the best with t 2.01, 34 to 51 cases each), and the slope on the scaled move is +0.0375 (corr 0.26, 78 cases).
- **F5:** That large-rise continuation is thin and concentrated. Of the 13 rises above 1.5 swings at 5 days, BTC's 5 lost -1.38 %, while ETH (4 cases, +9.6 %), XRP (2 cases, +45 %) and 2020 (8 cases, +13.0 %) carry the mean.
- **F6:** The book is profitable mostly from the coins' rise while held, not from the idea. Per case, the total move is +1.27 %, of which the normal drift is +0.86 % and the unusual move only +0.41 % (1.4 times the 0.29 % cost). The book's Sharpe is 1.465 against holding's 1.06, with a position on 92 % of the regime's days.

## Ideas
- `063-01.d2.e1.e1.e1.e2.e2.e1.c1_calm-uptrend-dip-rebounds` (from F3, F2): In a rising, calm market, the larger a coin's one-day fall measured in its usual daily swing, the larger its rise over the next 3 days beyond its normal drift.
- `063-01.d2.e1.e1.e1.e2.e2.e1.c2_calm-big-day-ten-days` (from F4, F1, F2): In a rising, calm market, the larger a coin's one-day rise measured in its usual daily swing, the larger its rise over the next 5 days beyond its normal drift, over the next 10 days instead.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
