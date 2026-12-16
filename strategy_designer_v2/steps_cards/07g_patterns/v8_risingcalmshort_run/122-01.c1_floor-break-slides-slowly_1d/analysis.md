---
line: 7.g patterns
backtest: 122-01.c1_floor-break-slides-slowly_1d
idea tested: 122-01.c1_floor-break-slides-slowly
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4451 USD
---
## Findings
- **F1:** In rising calm bars, how far the close sits below its 20-day high is the only feature that clearly sorts the coin's later unusual move. It holds at every horizon: Spearman rho -0.255 (p 0.0008, 171 non-overlapping cases) at 5 days, -0.289 (p 0.008, 84 cases) at 10 days and -0.469 (p 0.002, 41 cases) at 20 days. Over 20 days, the fifth furthest below the high fell 10.98 % more than drift (t 2.01). The fifth nearest the high rose 17.03 % more than drift (short-side move -17.03 %, t -3.75; Welch t of the difference -2.82).
- **F2:** The same gradient shows against the 60-day high: rho -0.280 (p 0.0035, 107 cases) at 5 days and -0.366 (p 0.007, 53 cases) at 10 days. At 10 days the fifth furthest below that high fell 6.87 % more than drift (t 2.41), and the fifth nearest it rose 12.10 % more than drift.
- **F3:** The depth of the floor break itself carries no gradient. For the close against the prior 20-day low, rho is -0.015 at 5 days, -0.015 at 10 days and -0.035 at 20 days, with every quintile t between -0.85 and 0.31. Only 11 break bars fall in rising calm in the explore half, too few to read their path, which averages 15.2 % at 20 days on overlapping returns.
- **F4:** Shorting rising calm bars in general earns nothing beyond drift at any horizon: -0.32 % at 5 days (t -0.33, 208 cases), -0.67 % at 10 days (t -0.34, 101 cases) and -2.01 % at 20 days (t -0.45, 49 cases).
- **F5:** The book lost on its trades and in one window above all. Its 25 short trades averaged -1.47 % after fees (median -2.89 %, 28 % winners, mean hold 11.9 days). Window w2 alone ran at -307.6 bps a day over 21 active days.
- **F6:** One weekday stands out in the next-day moves of rising calm bars. After a Friday close the coin rose 1.41 % the next day, a short-side return of -1.41 % (t -3.30, 148 cases); Monday's short-side next day was +0.90 % (t 2.22). Seven weekdays were tested, so only the Friday reading clearly stands out, and it is on the long side.

## Ideas
- No ideas: The one pattern that stands out (F1, F2) is the short leg of "distance below the recent high" in rising calm, which the regime map already holds in that cell (034-01.b1 nearness to high 10 days, 035-01.b1, 058-02.b1.b2.b1.b2.b1 calm rising range position, all "both"). The floor break itself carries no graded effect (F3), and the other angles are either long-side (F6) or do not stand out from the 14 features × 3 horizons, the weekdays and the windows examined (F4, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
