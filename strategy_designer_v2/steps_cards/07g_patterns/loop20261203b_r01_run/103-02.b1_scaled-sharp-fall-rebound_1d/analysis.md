---
line: 7.g patterns
backtest: 103-02.b1_scaled-sharp-fall-rebound_1d
idea tested: 103-02.b1_scaled-sharp-fall-rebound
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4414 USD
---
## Findings
- **F1:** Inside choppy agitated, the tested effect is there in the explore half and is graded. On down days, the next-day return above the coin's drift rises with the scaled size of the fall (slope 0.021 per unit of fall, day-clustered t 2.44, 314 cases on 222 days). By band of the fall it is +6.33 % for falls deeper than 2 usual swings (n 9), +3.35 % from 1 to 1.5 (t 2.28, n 35), and about +0.69 % for smaller falls (t about 1.3).
- **F2:** On down days, the width of the day measured against the coin's 90-day swing also predicts the next-day rise. The slope is 0.012 (day-clustered t 2.35, 314 cases, 222 days). The widest quartile of down days returns +2.71 % above drift (t 2.96, n 79), against +0.27 % for the narrowest (t 0.57). The book's best-gain quintile had a mean scaled width of 2.33 and a mean scaled fall of -1.21. Its worst quintile had 1.69 and -0.80.
- **F3:** Down days that close in the lowest fifth of their range return +1.47 % the next day above drift (t 2.63, n 105). Other close locations return +0.77 % to +1.59 % with t under 1.8, so where the close sits adds little beyond the fall and the width.
- **F4:** A fall over the prior 3 to 5 days adds only weakly. On down days, the median next-day excess falls across the quartiles of the 5-day scaled return: +1.72 %, +0.89 %, +0.18 %, -0.07 %. The book's gain is 1.15 % in the most-fallen quartile against 0.17 % to 0.44 % in the others. But the graded slopes are t 1.95 (3-day), 1.32 (5-day) and 0.91 (prior 4 days with the day's own fall included), so this cannot be told from chance after the many angles looked at.
- **F5:** Down days on Tuesday (UTC) are followed by +4.06 % above drift (t 4.91, n 50). 74 % of them are positive, they are positive in every year from 2017 to 2021, and their 3 largest cases make 26 % of the sum. Sunday shows +3.24 % (t 2.49, n 44); the other weekdays are near 0. The t is not clustered by day, and a weekday is a condition rather than a grade, so this is recorded but not turned into an idea.
- **F6:** Up days in the regime show no follow-through: excess of -0.60 % to +1.02 %, with every t under 1.6. The rebound lives on the down side only, which fits a long-only bet on falls.

## Ideas
- `103-02.b1.g1_wide-down-day-rebound` (from F2, F1, F3, F6): In a choppy, agitated market, on a day a coin falls, the wider that day's high-to-low range measured against the coin's usual daily swing over the past 90 days, the larger its rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
