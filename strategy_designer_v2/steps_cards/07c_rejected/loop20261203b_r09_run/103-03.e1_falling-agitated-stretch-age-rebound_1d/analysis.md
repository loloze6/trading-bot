---
line: 7.c no effect
backtest: 103-03.e1_falling-agitated-stretch-age-rebound_1d
idea tested: 103-03.e1_falling-agitated-stretch-age-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3796 USD
---
## Findings
- **F1:** The test graded something other than the stretch's age: the recorded forecast correlates only 0.24 with the raw age of the falling, agitated stretch. Because it is standardised against its own past 365 values and then clipped at 0, it was positive on 100 % of regime days in every age quintile. So the book was long through young stretches too, and the slope's t of 0.45 (147 cases) measures the standardised forecast, not the age the idea names.
- **F2:** Read on the raw age, the effect points the idea's way at each horizon. Young-third grid cases fall: −0.58 % excess over 3 days (n 34), −0.70 % over 5 days (n 20) and −3.37 % over 10 days (t −2.30, n 10). Old-third cases rise: +1.52 % over 3 days (t 1.44), +3.19 % over 5 days (t 1.46) and +4.72 % over 10 days (t 0.95).
- **F3:** The grading is monotone at 3 and 5 days (young < mid < old: −0.58/+1.13/+1.52 % and −0.70/+2.47/+3.19 %), but not at 10 days, where the mid third (+7.30 %) beats the old (+4.72 %). The slope on raw age stays weak at every horizon (t 1.01 at 3 days, 1.15 at 5, 1.07 at 10, 0.55 at 20) on few independent cases.
- **F4:** The pattern holds on both coins. Five-day returns in the older half of stretches are +5.22 % on BTC (n 12) and +5.95 % on LTC (n 18), against +0.35 % and +0.52 % in the younger half. Next-day returns in the first two raw-age quintiles (age ≤ 21 days) are +0.13 % and −0.45 %, against +1.17 %, +0.51 % and +1.04 % in the three older ones.
- **F5:** Across the 7 complete stretches, the coin returned −1.9 % on average over a stretch's first 10 days (median −5.1 %) and +25.4 % after its 20th day (min +9.1 %, all 7 positive).
- **F6:** Depth does not carry the effect. The 10-day excess by depth third is not graded (shallow +0.30 %, mid +11.9 %, deep +1.9 %); the 5-day regression with age and depth together gives age t 0.67 and depth t 0.19 (52 cases); time since the last 60-day low has slopes of t 1.07 at 3 days and 0.44 at 10 days.
- **F7:** The tested book's size is +0.29 % unusual move per 10-day case (t 0.16), under the 0.34 % trade cost. The old-half 5-day rises of about 5 % (F4) are more than ten times that cost.

## Ideas
- `103-03.e1.c1_stretch-age-five-day-rebound` (from F1, F2, F3, F4, F6, F7): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, counted from the day the stretch began, the larger its rise over the next 5 days: the coin keeps falling over the next 5 days early in the stretch, and rises more the older the stretch is.
- `103-03.e1.c2_stretch-age-three-day-rebound` (from F1, F2, F3, F4, F5): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, counted from the day the stretch began, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
