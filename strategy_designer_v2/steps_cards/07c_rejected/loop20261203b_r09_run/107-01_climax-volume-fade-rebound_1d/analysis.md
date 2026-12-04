---
line: 7.c no effect
backtest: 107-01_climax-volume-fade-rebound_1d
idea tested: 107-01_climax-volume-fade-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4167 USD
---
## Findings
- **F1:** The tested idea showed no effect at its 5-day horizon. Step 5 found a mean unusual move of -0.43 % with t -0.35 over 87 case-days and a fade slope of -0.002. My recount of the 2x climax with the low held gave +0.69 % with t 0.34 over 22 non-overlapping cases, and only 32 % of them ended above drift.
- **F2:** In falling agitated markets the coins rose more than their normal drift even without a volume climax. Over all regime bars the 5-day unusual move was +1.93 % (t 1.96, n 89) and the 10-day move +3.36 % (t 1.41, n 44). So most of the 5-day "rebound" belongs to the regime, not to the climax.
- **F3:** The climax situation does pay, but over 10 days rather than 5. After a climax of at least 1.5x the 20-day volume with the low held, the 10-day unusual move was +8.42 % (t 2.91, n 8, 87.5 % positive). The plan's 2x climax with the low held gave +4.03 % at 10 days (t 1.79, n 16, 75 % positive). Bars in the regime with no climax gave only +1.72 % at 10 days (t 0.60, n 34).
- **F4:** Grading by the fade showed only at 5 days, and weakly. Among held 2x climaxes the 5-day move rose with the fade tercile: low fade -3.43 % (t -2.21, n 9), mid +1.43 % (n 9), high +3.03 % (n 12). The Spearman correlation of fade with the move was +0.17 at 5 days (n 20) and +0.26 at 10 days (n 8). At 10 days, though, the 2x terciles fell from +5.40 % to +1.95 %.
- **F5:** The 3-to-5-day path after a climax sank before it rose. The 3-day unusual move after a held 2x climax was -0.05 % with only 23 % of cases positive (n 26). Climaxes whose coin had already risen since the climax day lost -1.88 % over 5 days (n 12) but gained +8.75 % over 10 days (t 4.35, n 10).
- **F6:** Results split by coin at the 5-day horizon. BTC gave -1.82 % (n 8) and BCH -1.27 % (n 3), while LTC gave +3.37 % (n 9). At 10 days, held 1.5x climaxes were positive on both BTC (+7.20 %, n 4) and LTC (+9.82 %, n 3).

## Ideas
- `107-01.c1_climax-fade-ten-day-rebound` (from F3, F5, F4, F2): In a falling, agitated market, after a day whose volume stood far above its 20-day average within the last five days, while no close since has gone below that day's low, a coin rises over the next 10 days. The more its volume has dropped since that day, measured as the climax day's volume against the mean volume of the days after it, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
