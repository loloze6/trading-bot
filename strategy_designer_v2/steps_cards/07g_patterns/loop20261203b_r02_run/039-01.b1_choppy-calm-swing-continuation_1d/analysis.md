---
line: 7.g patterns
backtest: 039-01.b1_choppy-calm-swing-continuation_1d
idea tested: 039-01.b1_choppy-calm-swing-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3658 USD
---
## Findings
- **F1:** The tested move is not there in the explore half. On the 108 non-overlapping 5-day choppy calm cases, the excess 5-day return by quintile of the 20-day swing-scaled move is -1.0 %, -1.0 %, -4.8 %, +2.5 % and -0.6 %, with no rise across the quintiles. The slope of the excess return on the scaled move is positive but has t 1.06, 0.81, 0.68, 0.16 and -0.14 on the five grid offsets. The step-5 size is an unusual move of -0.18 % (t -0.34) against a trade cost of 0.35 %.
- **F2:** On choppy calm days the long book days earn while the short ones do not: the mean daily gain is +0.17 % on 295 long coin-days against -0.016 % on 255 short coin-days. The long side still does not beat the coin's drift: the mean 5-day excess return over all choppy calm cases is -1.0 % (t -1.07, 108 cases).
- **F3:** The day's range in swing units looked like a long signal on the first grid but fades on the shifted grids. The slope of the 5-day excess return on it has t 2.66 at offset 0, then 1.63, 0.62, 0.71 and 0.08, with 82 to 88 cases each. That is not a finding after this many angles.
- **F4:** The close's place in the day's range is not stable either. Its slope has t +2.04 at offset 0 and -1.85 at offset 1. By year, its terciles point different ways: the top tercile does best in 2019 but worst in 2021.
- **F5:** The other angles show no pattern clear of chance: no 5-day excess-return quintile reaches |t| ≥ 2 for the 5-day move, the place in the 20-day range or the volatility level. The one exception is a middle quintile of the 1-day return (|t| 3.8), which is non-monotone. Daily returns by weekday range from -1.0 % to +1.0 % on only 74 to 84 days each. The 20 largest and 20 worst book days had the same position (0.59 vs 0.52) and the same scaled move (5.3 vs 5.6).

## Ideas
- No ideas: The idea's own move is absent here (-0.18 % per case, t -0.34, under the 0.35 % cost). Across the forecast, the sides, close position, range position, day width, volatility, weekday and the extreme book days, the only patterns (F3, F4) lose their sign or strength when the 5-day grid is shifted. That leaves nothing in choppy calm long that stands out after this many looks.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
