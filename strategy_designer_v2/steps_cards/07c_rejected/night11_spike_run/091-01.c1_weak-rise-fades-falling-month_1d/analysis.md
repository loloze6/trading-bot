---
line: 7.c no effect
backtest: 091-01.c1_weak-rise-fades-falling-month_1d
idea tested: 091-01.c1_weak-rise-fades-falling-month
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4006 USD
---
## Findings
- **F1:** The tested effect is absent at the plan's horizon and at the horizons around it: up days in coins down over the past 30 days have a mean excess 3-day return of -0.18 % (t -0.28, 545 grid cases on 216 days), and the rise in usual moves does not rank the later return (Spearman rho 0.005 at 1 day, 0.006 at 3 days, 0.054 at 5 days and 0.006 at 10 days; n 1550, 545, 281 and 137).
- **F2:** Two opposite gradings cancel each other. In the more agitated half of these cases (30-day swing above the 90-day swing, a proxy for the profile's agitation), the larger the rise in usual moves, the weaker the later return: Spearman rho -0.18 over 2 days (p 0.016, n 177), -0.26 over 3 days (p 0.006, n 110) and -0.28 over 5 days (p 0.029, n 59). In the calm half the sign is the other way: rho +0.10 (p 0.07), +0.12 (p 0.06) and +0.08 (p 0.39).
- **F3:** What the market did instead, outside that split, is a next-day follow-through lower after the weakest rises: falling-month up days of at most 0.5 usual moves have a mean excess next-day return of -0.73 % (t -2.34, 824 cases on 415 days). After 0.5 to 1 usual move it is -0.45 % (t -1.36), and after 1 to 1.5 it is -0.03 %. The same small rises in rising months show +0.01 % (t 0.03), and by 3 days the small-rise bin has faded to -0.69 % (t -1.06).
- **F4:** The fade is concentrated in a few coins and is not steady across years: the 3-day excess is -2.98 % in DOGE (t -2.42, 29 cases) and -1.09 % in XRP (t -1.43), but +3.71 % in AAVE and +1.26 % in BCH. By year it ranges from -1.83 % in 2019 (t -1.82) to +2.60 % in 2017.
- **F5:** The shape of the up day adds no grading: the size of the upper wick gives rho -0.045 over 3 days (p 0.29, n 545), and where the bar closes in its range gives no ordered pattern (3-day excess +0.01 % for a high close and -1.26 % for a middle close, both with |t| under 1.6).

## Ideas
- `091-01.c1.c1_agitated-falling-month-jumps-fade` (from F2, F1): In a coin that has fallen over the past 30 days, in an agitated market, the larger a one-day rise is against its usual daily move (its daily return over the standard deviation of its daily returns over the past 30 days), the more the coin falls over the next 3 days.
- `091-01.c1.c2_weak-rise-fails-next-day` (from F3, F4): In a coin that has fallen over the past 30 days, the smaller a one-day rise is against its usual daily move (its daily return over the standard deviation of its daily returns over the past 30 days), the more the coin falls over the next 1 day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
