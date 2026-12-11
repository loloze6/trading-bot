---
line: 7.c no effect
backtest: 041-01.g1_falling-agitated-fall-rebound_1d
idea tested: 041-01.g1_falling-agitated-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3871 USD
---
## Findings
- **F1:** In the explore half, inside falling agitated, the next-day rebound grows with the fall only in the middle of the scale: falls of 1 to 1.5 of the 30-day standard deviation gave +2.72 % above the coin's drift (t 2.51, 19 cases), falls of 0.5 to 1 gave +0.84 % (t 1.12, 37), and falls under 0.5 gave +0.02 % (t 0.05, 97); falls beyond 1.5 standard deviations number only 2. On every case of the plan's data, step 5's slope t is -0.22 over 1379 cases.
- **F2:** The rebound after a scaled fall builds over several days rather than one. Falls of 1 to 1.5 standard deviations gave +6.54 % above drift over 2 days (t 3.59), +7.58 % over 3 days (t 3.39) and +8.13 % over 5 days (t 3.85), against +2.72 % over 1 day (19 overlapping cases). On non-overlapping day-clustered grids the slope on the fall stays positive at every horizon: 1.70 % per standard deviation with t 1.75 over 1 day (154 cases), t 1.13 over 3 days (47 cases), and 5.87 % per standard deviation with t 1.41 over 5 days (35 cases).
- **F3:** In this regime, rises are not given back over the following days; the market drifts up after them. Rises of 0 to 0.5 standard deviations were followed by +2.69 % above drift over 3 days (t 3.10, 88 cases) and +4.73 % over 5 days (t 4.47). Rises of 0.5 to 1 were followed by +2.32 % over 3 days (t 2.74). Only small falls, of 0 to 0.5, are followed by about nothing (-0.47 % over 3 days, t -0.66).
- **F4:** Large falls that closed in the lowest quarter of the day's range rebounded the most: +3.20 % above drift the next day (t 2.47, 13 cases) and +6.22 % over 3 days (t 3.46). Falls closing at 0.25 to 0.5 of the range gave +3.49 % the next day (t 1.79, 5 cases), and none closed in the top quarter.
- **F5:** The book's recorded forecast is the fall standardised over 60 days and capped. It saturates at 15 to 20 on half the active bars (92 of 185). By forecast band, the next day returned -0.60 % for the lowest band (47 cases), +0.22 % for the middle band (46) and +0.91 % for the top band (92), so the position's grading barely tracks the size of the move.
- **F6:** The 3-day rebound after falls larger than 0.8 standard deviations holds on most coins and in every year:
- **F7:** Over the plan's 1-day horizon the move per case (+0.35 % in total, +0.27 % unusual, t 0.97) only equals the 0.34 % cost of a trade. Over 3 days the excess move after falls of 1 to 1.5 standard deviations (+7.6 %, F2) is more than twenty times that cost.

## Ideas
- `041-01.g1.c1_scaled-fall-three-day-rebound` (from F1, F2, F6, F7): In a falling, agitated market, the larger a coin's one-day fall measured against the standard deviation of its daily returns over the last 30 days, the larger its rise over the next three days.
- `041-01.g1.c2_fall-closing-at-low-rebounds` (from F4, F2, F1): In a falling, agitated market, the larger a coin's one-day fall measured against the standard deviation of its daily returns over the last 30 days, and the nearer that day's close to its low, the larger its rise over the next three days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
