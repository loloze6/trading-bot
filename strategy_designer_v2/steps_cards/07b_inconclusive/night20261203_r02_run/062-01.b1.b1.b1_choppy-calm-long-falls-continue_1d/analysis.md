---
line: 7.b inconclusive
backtest: 062-01.b1.b1.b1_choppy-calm-long-falls-continue_1d
idea tested: 062-01.b1.b1.b1_choppy-calm-long-falls-continue
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2307 USD
---
## Findings
- **F1:** In the explore half the effect points the way the idea predicts, but it rests on few cases. On the plan's 10-day grid, shorts after a forecast below 0 earn a |forecast|-weighted 7.2 % beyond the coin's drift, with a day-clustered t of 2.91. That is 24 cases on 18 days, with 83 % of them in the short's favour. On every window, step 5 reads the same side but weaker: 3.0 %, t 1.51, 112 cases on 66 days. The idea's size is +1.84 % (t 1.73), which is 0.133 of a usual move.
- **F2:** The effect is mixed by size, not by coin. Every coin with cases shows a positive excess short return over 10 days: BTC 7.1 % (t 1.35, 6 cases), LTC 4.5 % (t 2.12, 10), XMR 7.7 % (t 2.42, 6) and ADA 16.6 % (2). Each coin alone has too few cases to be sure.
- **F3:** The effect does not sit in one period. Every year with cases is positive: 2016 1.8 % (3 cases), 2018 10.6 % (2), 2019 2.5 % (3), 2020 17.9 % (3) and 2021 6.9 % (13). The test is held back by its case count, not by a period where the effect is reversed.
- **F4:** The test was starved of data.
- **F5:** The effect is on the idea's side at every horizon, so the 10-day horizon is not the problem. Weighted excess short returns are 3.4 % at 5 days (t 2.59, 45 cases), 7.2 % at 10 days (t 2.91, 24 cases) and 11.5 % at 20 days (t 1.62, 13 cases).
- **F6:** The grading the idea claims does not show yet. Across |forecast| terciles at 10 days, the weighted excess returns are low 10.2 %, mid 6.0 % and high 7.4 %, on 8 cases each. With this few cases a slope cannot be read; step 5's slope came out barely positive at 0.00097.
- **F7:** The move is large enough to pay. The total move per case is 3.9 times the 0.34 % cost of a trade, and the unusual move is 5.4 times it. The book's shortfall is its Calmar of 0.21, not a move too small for its costs.

## Ideas
- `062-01.b1.b1.b1.b1_choppy-calm-falls-all-coins` (from F1, F2, F3, F4, F7): In a choppy, calm market, a coin whose 20-day return is more negative, measured against its 30-day daily swing, falls further over the next 10 days. The larger the swing-scaled 20-day fall, the larger the further fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
