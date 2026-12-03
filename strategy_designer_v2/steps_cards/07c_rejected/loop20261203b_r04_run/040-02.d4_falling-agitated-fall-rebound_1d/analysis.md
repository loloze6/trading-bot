---
line: 7.c no effect
backtest: 040-02.d4_falling-agitated-fall-rebound_1d
idea tested: 040-02.d4_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4202 USD
---
## Findings
- **F1:** In the explore windows' falling agitated bars, the next-day excess return falls step by step as the day's return in 30-day standard deviations rises. After falls of 0.75 to 1.5 of them it is +1.81 % (48 cases). After smaller falls it is +0.69 % (113). After rises of 0 to 0.75 it is +0.02 % (142), after rises of 0.75 to 1.5 it is −0.06 % (49), and after rises above 1.5 it is −1.13 % (26). So the pattern grades across the whole range of the day's move, not only on down days.
- **F2:** In falling agitated markets, the down days alone give a weak grading, with a slope of next-day excess return on the size of the fall of +0.0172 (t 1.34, clustered by day). Their level is clearer: a mean next-day excess of +1.18 % (161 cases, t 1.96 by day) against −0.29 % after up days (291 cases). Over all days, the slope on the day's scaled return is +0.0069 (t 1.79, 152 days).
- **F3:** The grading is not in the plan's own test. On every window, the slope on the recorded forecast had t 0.74 over 972 days, with a +0.02 % unusual move per case (t 0.09) and a +0.12 % total move. That total move is 0.4 times the 0.33 % cost of a trade. The forecast column correlates only −0.74 with the day's scaled return, and the post-pipeline values could not be read in this record (0 parsed). The check-half windows must therefore carry much less than the explore half's +1.18 %.
- **F4:** The rebound after a down day is specific to falling agitated markets. In falling calm markets the next-day excess after down days is −0.12 % (t −0.45, 757 bars), and the slope is t 0.30. In agitated markets that are not falling it is +0.63 % (t 1.56). This matches the brief's claim that agitation, not the fall itself, carries the effect.
- **F5:** The falling agitated down-day rebound is positive on every coin and every explore window that has cases. By coin it runs from +0.39 % on XMR (16 cases) to +2.23 % on ZEC (21). By window it is +0.72 % (w10), +2.25 % (w13), +1.36 % (w14) and +0.64 % (w17). The within-coin correlation of fall size with the next day is near zero on XRP (0.006) and ZEC (−0.009), and 0.20 to 0.34 on BCH, LTC and XMR.
- **F6:** The effect lives at one day: in falling agitated markets the two-day slope on the scaled day's return has t 0.29 (189 non-overlapping cases). Falls deeper than 1.5 of the coin's 30-day standard deviation almost never occur there (1 case), because the 30-day swing is already large in an agitated market.
- **F7:** Where the day closes in its range adds little beyond the day's return. Among falling agitated down days, the next-day excess is +1.32 % after a close in the bottom quarter (61), +1.00 % in the second quarter (62) and +0.69 % in the upper half (37).

## Ideas
- `040-02.d4.c1_agitated-weak-day-rebound` (from F1, F2, F4, F6): In a falling, agitated market, the weaker a coin's one-day return against the standard deviation of its daily returns over the past 30 days, from a strong rise down to a sharp fall, the larger its rise over the next day.
- `040-02.d4.c2_agitated-low-close-fall-rebound` (from F2, F5, F7): In a falling, agitated market, the larger a coin's one-day fall against the standard deviation of its daily returns over the past 30 days, the larger its rise over the next day, more strongly the nearer the day closes to its low.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
