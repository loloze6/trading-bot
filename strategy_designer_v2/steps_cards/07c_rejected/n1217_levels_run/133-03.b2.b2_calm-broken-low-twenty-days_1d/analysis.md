---
line: 7.c no effect
backtest: 133-03.b2.b2_calm-broken-low-twenty-days_1d
idea tested: 133-03.b2.b2_calm-broken-low-twenty-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4201 USD
---
## Findings
- **F1:** On the explore half, the touch count does not grade the move after a broken much-tested low. The 20-day slope of the return beyond drift on the component's size is -0.00057 (t -0.04, 64 cases), and at 5 days it is -0.00123 (t -0.27, 149 cases). The size terciles at 20 days are flat at -4.7 %, -8.0 % and -4.6 % against the coin's mean drift, with t -0.97, -2.27 and -0.94.
- **F2:** The fall that looks real after the break on the explore half mostly comes from the coin's mean drift. Measured against the mean drift, the 64 cases at 20 days show -5.8 % (t -2.18, 56 days). Their total move is only -0.8 %, and against the coin's median drift it is -0.72 %. Their share ending up is 45 %, against 45 % for every calm start.
- **F3:** The broken-low situation differs little from any calm bar. Over 20 days, every calm start shows a total of +2.0 % and a median of -1.2 % (161 cases). The calm starts without the situation show +2.1 % and -1.1 % (138 cases). The situation cases show -0.8 % and -2.5 %. The gap is about 1 to 3 points, against a usual 20-day move of 23.8 %.
- **F4:** The sign depends on the year, not on the level. The 20-day step-5 signals fell beyond mean drift in 2018 (-21.8 %, 8 cases) and 2019 (-8.8 %, 20 cases). They rose in 2020 (+20.8 %, 8 cases, every one up). Every calm start shows the same pattern: 2018 at -16.6 %, 2020 at +4.7 %, 2017 at +32.2 %. The market's own swings drive the result.
- **F5:** Over all windows, step 5 finds the short side's unusual move at -0.40 % per case (t -0.24, 296 cases, 219 days). The check half therefore points against the explore half's apparent fall.
- **F6:** The book's 139 explore-half short trades, held 20.2 days on average, lost 5.5 % each before fees (median -3.9 %). Once a much-tested low broke, the coin on average rose while the book was short.
- **F7:** No regime and no horizon holds a reliable, graded fall. At 20 days, the falling trend shows a total of -1.75 % (t -1.69 against mean drift, 40 cases) and the choppy trend +0.9 % (15 cases). By how fresh the break was at 5 days, ages 1, 2-5 and 6-20 days give -0.2 %, -3.2 % and +0.7 % (99, 34 and 15 cases). That is not monotone.

## Ideas
- No ideas: The theme's effect is not in the data: the touch count does not grade the move after a break (F1), the apparent fall is the coin's mean drift and the year's direction rather than the level (F2, F3, F4), and over all windows the effect is about zero (F5), so no amended or opposite idea on the theme has support.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
