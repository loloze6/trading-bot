---
line: 7.g patterns
backtest: 107-02_climax-volume-quick-normalisation_1d
idea tested: 107-02_climax-volume-quick-normalisation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4332 USD
---
## Findings
- **F1:** In falling agitated bars, the coin's largest log volume ratio of the last 5 days (each day's volume over its prior 20-day mean) grades the next 5-day unusual move. On the first 5-day grid, Spearman rho is 0.27 (p 0.011, 86 cases), and the upper half minus the lower half is +5.5 % (5.1 % against -0.4 %, Welch t 2.70). The day-clustered slope is weaker, t 1.58 over 40 days.
- **F2:** Pooled over the five 5-day grid offsets, which overlap and so are not independent cases, the falling agitated quintiles of that 5-day peak volume ratio rise in order: +0.9 %, +1.3 %, +1.4 %, +2.6 % and +4.2 % unusual move over 5 days, 84 cases each. The top quintile's move is about 14 times the 0.29 % cost of a trade. On the single grids, the grading is weak away from offset 0: rho 0.01 to 0.08 and Welch t 0.07 to 1.27 at offsets 1 to 4.
- **F3:** The grading holds coin by coin in falling agitated bars (all offsets, above against at or below the median peak volume ratio):
- **F4:** The grading is specific to falling agitated markets. On the same 5-day grid, rho is 0.27 there, against:
- **F5:** Two parts of the tested idea add nothing; the size of the recent volume spike is what matters:
- **F6:** At 10 days, the first grid shows the same grading, larger but on few cases: rho 0.40 and upper minus lower +13.7 % (Welch t 2.85, 41 cases on 19 days). The falling agitated baseline is already positive (+1.6 % unusual over 5 days, t 1.74, 103 cases), against -0.1 % in other regimes.

## Ideas
- `107-02.g1_climax-size-graded-rebound` (from F1, F2, F3, F4, F5): In a falling, agitated market, a coin rises over the next 5 days, and the higher its largest daily volume of the last 5 days stood above its prior 20-day average volume, the larger that rise.
- `107-02.g2_climax-size-ten-day-rebound` (from F6, F1, F4): In a falling, agitated market, a coin rises over the next 10 days, and the higher its largest daily volume of the last 5 days stood above its prior 20-day average volume, the larger that rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
