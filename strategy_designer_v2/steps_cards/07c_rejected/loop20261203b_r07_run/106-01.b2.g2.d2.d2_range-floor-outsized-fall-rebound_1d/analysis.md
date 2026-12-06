---
line: 7.c no effect
backtest: 106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound_1d
idea tested: 106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4349 USD
---
## Findings
- **F1:** Over the plan's 3-day horizon the tested idea has no measurable effect: step 5 found an unusual move of +0.14 % per case (t 0.25, 360 cases on 270 days, strength 0.022), which is 0.5 times a trade's 0.30 % cost. Yet its grading inside the cases holds: top-half minus bottom-half Welch t 2.07.
- **F2:** The rebound after falls is concentrated on the next day. On choppy agitated regime bars, down days show an unusual 1-day move of +0.96 % (t 1.82, 304 cases), against 0.00 % after up days (355 cases). At 3 days the gap closes: down +1.02 % (t 0.80, 90 cases), up +1.11 % (t 0.86, 131 cases).
- **F3:** The next-day rebound lives in the largest falls against the coin's usual daily move (the 1-day return over the 20-day mean absolute return). The quintile of biggest falls shows +2.29 % unusual over 1 day (t 2.70, 121 cases), while the four other quintiles show between -0.30 % and +0.59 % (t from -0.53 to 0.65). Over 3 days that same quintile shows +2.51 % with only t 1.28 (40 cases).
- **F4:** After down days, the next-day rise is graded by how low the close sits in the coin's 20-day high-to-low range. By quartile from lowest to highest it is +1.50 % (t 1.16, 102 cases), +1.12 % (t 1.83, 70), +0.85 % (t 1.17, 73) and +0.24 % (t 0.24, 40).
- **F5:** Up days closing in the lowest range quartile do not rebound the next day: -1.12 % (t -0.92, 55 cases), against +1.50 % for down days in the same quartile. This is the down-versus-up asymmetry the brief claims.
- **F6:** The book's own active bars earn more over 1 day than over 3 days per bar held: +1.45 % unusual over 1 day (t 1.72, 158 cases) against +1.68 % over 3 days (t 0.78, 50 cases). The book's Sharpe of 0.78 trails holding the coins by 0.35. Measured over 3 days, the 3-day hold dilutes a 1-day effect.

## Ideas
- `106-01.b2.g2.d2.d2.c1_outsized-fall-next-day-rebound` (from F1, F2, F3, F6): In a choppy, agitated market, on a down day that closes below the coin's 200-day mean, the larger the day's fall relative to the coin's usual daily move over the past 20 days, and the further the close sits below that mean, the larger the rise over the next day.
- `106-01.b2.g2.d2.d2.c2_down-day-range-floor-next-day` (from F2, F4, F5): In a choppy, agitated market, on a down day, the lower the close sits in the coin's high-to-low range of the past 20 days, the larger the rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
