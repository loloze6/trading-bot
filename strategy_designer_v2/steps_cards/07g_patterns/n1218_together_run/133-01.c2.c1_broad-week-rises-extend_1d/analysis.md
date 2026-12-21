---
line: 7.g patterns
backtest: 133-01.c2.c1_broad-week-rises-extend_1d
idea tested: 133-01.c2.c1_broad-week-rises-extend
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3967 USD
---
## Findings
- **F1:** Over 10 days the contrast the brief claims is not in these bars. Signed by the coin's own 5-day direction, big moves made against the other coins' mean move continue (+18.5 % excess, 14 cases, t 1.41), and big moves made with it also continue (+2.1 %, 188 cases, t 0.62). The coin's move relative to the others' does not order the next 10 days: Spearman -0.034 against the excess return (605 non-overlapping cases), and the rel5 quintiles run +5.2 %, -2.4 %, -1.4 %, -3.6 %, +2.1 % with no trend.
- **F2:** The tested idea's broad up-weeks show no reliable extension at any horizon. The share of other coins up above 75 % with the coin up gives +2.5 % excess over 10 days (159 cases, 47 days, t 1.46). The quintiles of the others' volatility-scaled 5-day move are not monotone (top quintile +3.5 %, t 1.35 at 10 days; -1.7 %, t -0.28 at 20 days).
- **F3:** The single largest pattern is the coin's own volatility-scaled 5-day rise, in its top quintile: +8.3 % excess over 10 days, strength 0.32 (110 cases, 55 days, t 2.20), positive on 7 of 8 coins and in 3 of 4 window groups (w10-13: -1.0 %). It fades at 5 days (t 1.65) and at 20 days (t 0.53), and it is not graded below the top (quintiles 0 to 3: +0.0 %, +0.2 %, -2.2 %, -1.5 %).
- **F4:** The other cells read about 60 cells in all (by regime, weekday, quintiles of four measures at three horizons), and none stands out beyond what that many reads give by chance. The largest are the others' 5-day mean move in its top quintile at 10 days (+5.9 %, t 2.44, but its second quintile is -6.3 %, t -1.88), rising calm (-4.9 %, t -2.21, 35 cases) and choppy calm (-4.8 %, t -2.07, 56 cases); the weekdays reach |t| 1.84 at most.

## Ideas
- No ideas: The brief's contrast between broad and lone moves does not show here (F1, F2). The one pattern near significance is a coin's own volatility-scaled rise continuing (F3), which is not graded, does not hold across horizons, and repeats the swing-scaled rise-continuation books the map already holds. The remaining cells are within chance for the roughly 60 angles read (F4).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
