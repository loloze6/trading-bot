---
line: 7.g patterns
backtest: 064-01.g2.c1.c2.c1_volume-swell-fades-ten-days_1d
idea tested: 064-01.g2.c1.c2.c1_volume-swell-fades-ten-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3654 USD
---
## Findings
- **F1:** In rising agitated bars the coins beat their normal drift over 10 days rather than fall: the mean 10-day excess return on the non-overlapping grid is +1.10 % (t 0.59, 135 cases), so the short side has no base to start from in this regime.
- **F2:** The book lost on its short side and earned on its long side in the regime: mean daily gain -0.080 % over 591 short coin-days (sum -0.47) against +0.152 % over 793 long coin-days (sum +1.20).
- **F3:** The tested volume ratio grades the wrong way for a short only weakly: 10-day excess return is +12.6 % in the lowest volume-growth tercile, +2.1 % in the middle one and +0.7 % in the highest (t high minus low -1.34, Spearman rho -0.18, p 0.17, 58 cases), so it cannot be told from chance.
- **F4:** The strongest grading was on the long side, not the short: coins stretched furthest above their 20-day mean, in units of their volatility, beat drift by +4.1 % over 5 days (top tercile t 2.24, rho 0.14, p 0.037, 231 cases) and +7.0 % over 10 days (t 2.58, 114 cases), but the sign flips on ETH (-0.7 % against +2.0 % for the rest).
- **F5:** The candidates on the short side did not stand out: the top tercile of 20-day volatility ran -1.4 % over 5 days (t -0.95, 231 cases) and -3.6 % over 10 days (t -1.23, 114 cases); the top tercile of 50-day distance ran -5.2 % over 10 days (t -1.23, 73 cases), but +2.1 % against +0.4 % on BTC, its largest coin; recent range width graded -0.27 (p 0.043) on only 58 cases, and its top tercile was not below zero (t -0.75).
- **F6:** No calendar or run pattern stood out once corrected for the many angles: the next-day return by weekday peaked on Sunday at +1.30 % (t 2.35, 198 days), one of seven weekdays; the length of the up-day run (rho 0.05, p 0.41), upper wicks (rho 0.03) and volume spikes (rho 0.01) showed nothing.

## Ideas
- No ideas: Across about thirty angles in rising agitated bars (past returns over 5 to 30 days, distance from the 20- and 50-day means, volatility level and change, range width, wicks, close position, up-day runs, volume growth and spikes, weekday), nothing graded a short with a t near 2 or held on all coins. The only pattern near significance is a long-side continuation (F4), which is off this research's short side and already resembles the rising-market continuation ideas the map holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
