---
line: 7.c no effect
backtest: 134-01_burst-rise-falls-back_1h
idea tested: 134-01_burst-rise-falls-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5899 USD
---
## Findings
- **F1:** Rises made in volume bursts did not fall back. At 48 hours, 24-hour rises in the top share quintile (top-2-hour share of the day's volume at or above about 0.43) went on by +0.31 % against drift (t 0.52, 372 cases, 302 days). The top quartile went on by +0.05 % (t 0.09, 487 cases). This matches the verdict's -0.03 % unusual move (t -0.20, 4769 cases, 2032 days).
- **F2:** How the volume was spread separated nothing, and where it leaned it leaned against the theory. In day-clustered regressions of continuation on the top-2 share, controlling for move size and total volume, the share coefficient was +0.19 (t 0.91) for falls and +0.26 (t 1.31) for rises at 48h. At 24h it was +0.22 (t 1.46) for falls and -0.05 (t -0.33) for rises. All four t values are below 2, and three of the four point the other way (bursts continue more).
- **F3:** The quintile picture has no gradient in the share. For 48h rises, continuation ran from q1 to q5 as -0.52 %, +0.09 %, -0.36 %, -0.11 %, +0.31 % (every |t| < 0.9). For 48h falls it ran +0.42 %, -1.54 %, +0.18 %, +0.41 %, +0.30 % (every |t| < 1.2). Spread-out moves (q1) did not continue more than burst moves (q5) on either side.
- **F4:** The one reversal with a usable t comes from the size of the day's fall alone, not the shape of its volume. For falls at 24h, larger standardised falls bounced (absz coefficient -0.33, t -3.22) while the share added +0.22 (t 1.46). The same reading weakens to t -1.29 at 48h and is absent for rises (t -0.70).
- **F5:** The best-looking burst subsets do not hold across periods or detail. High-share falls continued at 48h:
- **F6:** The book could not pay even had the effect been there. The total move per case was -0.29 % against a trade cost of 0.34 % (-0.8 times the cost). The book's Sharpe was -1.12, its yearly return -20.4 % over 9.27 years, and its mean on days in a position -13.30 bps.

## Ideas
- No ideas: the theme's effect is not in the data. Across 24h, 48h and 120h, both sides, every regime and every coin, how a day's volume was spread across its hours did not separate moves that reverse from moves that continue (F1–F3). The only graded reaction found depends on the size of the day's fall, not on the shape of its volume (F4), and the burst subsets that look promising turn over by year and by detail (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
