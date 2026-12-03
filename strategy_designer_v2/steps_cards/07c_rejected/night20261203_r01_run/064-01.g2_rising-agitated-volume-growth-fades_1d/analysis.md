---
line: 7.c no effect
backtest: 064-01.g2_rising-agitated-volume-growth-fades_1d
idea tested: 064-01.g2_rising-agitated-volume-growth-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4180 USD
---
## Findings
- **F1:** The plan's test shows no effect. The main measure is +0.0022 with t +0.31 over 320 independent days (740 grid cases). The unusual move is +0.11 % per 5-day case (t 0.16, 322 days), a strength of -0.004 of the coin's usual 11.18 % move. The total move of +0.29 % is only 1.0 times the 0.29 % cost of a trade.
- **F2:** In this regime the market rose, which works against a short. On the regime grid, coins rose +1.6 % on average over 5 days (274 cases, excess over drift +0.18 %) and +6.4 % over 20 days (62 cases). The cases on the short side (volume grown) still ended +0.49 % above the coin's drift over 5 days (t 0.40, 113 cases).
- **F3:** The volume effect appears only at the two ends of the volume change, not as a graded line. On the raw 30-day log volume ratio from the record (274 five-day cases), the Spearman correlation with the excess 5-day return is only -0.028. The quintiles do not move in step: shrunk +2.74 %, then -0.33 %, -0.58 %, +1.09 %, grown -2.04 %. The forecast quintiles point the idea's way but weakly: most short -1.36 % against most long +1.74 %, Welch t -1.0.
- **F4:** The idea's direction grows with the horizon on the volume ratio measured inside each window. Its Spearman correlation with the excess return is -0.07 at 1 day, -0.10 at 3 days, -0.14 at 5 days, -0.18 at 10 days and -0.21 at 20 days. Top-minus-bottom quintile gaps are -1.8 % at 1 day (t -2.2, 642 cases), -10.0 % at 5 days (t -2.0, 121 cases) and -38.2 % at 20 days (t -1.3, only 26 cases on 17 days).
- **F5:** The short side works early in a rising agitated period and fails late (5-day excess return of the shorted cases):
- **F6:** Where the short holds is uneven across coins and years.
- **F7:** Grown volume follows weaker 5-day excess returns whatever the past month's rise. With a below-median 30-day return, grown volume gives -0.26 % against +2.28 % for shrunk volume. With an above-median 30-day return, it gives +1.31 % against +7.01 % for shrunk volume (121 cases).

## Ideas
- `064-01.g2.c1_early-phase-volume-growth-fades` (from F5, F3, F6): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the lower its return over the next 5 days, only while the coin has entered this market within the last few weeks.
- `064-01.g2.c2_volume-growth-fades-over-weeks` (from F4, F2, F7): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the lower its return over the next 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
