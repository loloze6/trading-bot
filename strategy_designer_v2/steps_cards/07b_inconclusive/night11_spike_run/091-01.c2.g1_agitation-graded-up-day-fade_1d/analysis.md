---
line: 7.b inconclusive
backtest: 091-01.c2.g1_agitation-graded-up-day-fade_1d
idea tested: 091-01.c2.g1_agitation-graded-up-day-fade
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.1911 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar. The mean drift-adjusted one-day give-back is +0.32 % per short case with t 1.37 (876 cases, 433 days). The size reading agrees: unusual move +0.54 %, 0.108 of the coin's usual 4.85 % move, t 1.94 over 319 days. This is a positive effect too small and too noisy for this data to show clearly, not an absent one.
- **F2:** The give-back lives at the plan's one-day horizon and nowhere longer. In the explore half the drift-adjusted give-back is +1.03 % at 1 day (t 1.50, 131 cases), then +0.08 % at 2 days (t 0.07), +0.02 % at 3 days (t 0.01) and -0.07 % at 5 days (t -0.05). The test measured the idea where it shows.
- **F3:** The grading by agitation, the idea's own claim, is not in the data. Step 5's supporting check fails: the larger half of |forecast| minus the smaller half is -0.15 %. By forecast quintile in the explore half, the most agitated fifth gives back +0.50 % at 1 day (t 0.43), against +2.17 % for the least agitated fifth (t 1.98). At 3 days the most agitated fifth carries on by -3.34 % (t -2.40).
- **F4:** The effect is uneven across coins. LTC carries it at +1.37 % (t 2.20, 66 cases) and XMR adds +0.92 % (t 1.13, 37 cases), while XRP is -0.31 % (t -0.10, 23 cases). Only 4 of the 12 brief coins appear in the explore half, so the case count is thin per coin.
- **F5:** The sign is the same in every year: +1.45 % in 2018, +1.44 % in 2019, +0.91 % in 2020 and +0.88 % in 2021, with t between 0.63 and 1.48. It is positive in 7 of 8 windows, w16 the exception at -3.18 % on 14 cases. This is a consistent small effect that each year's few cases cannot show alone.
- **F6:** Per case, the total move of +0.46 % is only 1.4 times the 0.32 % trade cost. The book earns +1.0 % a year at a Sharpe of 0.20, against a holding Sharpe 0.58 higher. Even if confirmed, the one-day move is thin against cost.

## Ideas
- `091-01.c2.g1.b1_agitated-up-day-fade-more-coins` (from F1, F2, F4, F5): In a falling market, the more a coin's swing over the past 30 days exceeds its usual swing over the past year, the more a modest one-day rise is given back over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
