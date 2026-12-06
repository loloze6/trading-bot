---
line: 7.g patterns
backtest: 104-04.b1_wide-three-day-rise-more-coins_1d
idea tested: 104-04.b1_wide-three-day-rise-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3700 USD
---
## Findings
- **F1:** Inside rising agitated markets, the 3-day range against the 20-day mean daily range does not grade the 5-day excess return: the bottom tercile gains +3.29 % and the top tercile +3.05 % (Welch t -0.07, Spearman 0.048, 168 grid cases), which matches step 5's no effect (t -0.29, unusual move -0.35 % per case, t -0.44 over 357 days).
- **F2:** The latest single day's range does no better: the top tercile of the 1-day range against the 20-day mean earns -0.08 % excess over 5 days against +3.41 % for the bottom tercile (t -1.24, 168 cases), so neither the multi-day nor the one-day stretch carries the brief's effect.
- **F3:** The 3-day return looked like the one grading variable (top tercile +1.89 %, bottom -5.65 %, t 3.08, 194 cases on the offset-0 grid), but it does not hold up. On the five possible 5-bar grids its Spearman with the 5-day excess return is 0.174, 0.000, -0.018, -0.061 and 0.130 (164 to 168 cases each), so its sign depends on which bars are sampled.
- **F4:** By window, rising 3-day stretches beat falling ones in only 5 of the 10 windows that have both (w5, w11, w15, w16, w17 better; w6, w7, w10, w13, w14 worse), so the offset-0 gap of +5.09 % against -1.47 % (t 2.71) is not a steady effect.
- **F5:** The other angles show nothing that stands out after this many looks. Where the close sits in its 3-day range gives t 1.75. Distance from the 20-day high gives t 1.75, and nearness to a high is already held in rising markets (034-01, 034-01.b1). The combination of a wide range with a close high in that range earns +4.77 % against -0.69 % for a wide range with a low close, on only 41 and 43 cases. No weekday reaches |t| 1.4 (largest: Saturday -4.2 %, t -1.39).
- **F6:** The book's edge is the coin's drift, not timing: the total move per case of +0.46 % is 1.5 times the 0.31 % cost of a trade, while the unusual move of -0.35 % is negative. This fits a Sharpe of 0.56 that beats holding by only 0.13 and a Calmar of 0.38.

## Ideas
- No ideas: Across the range, return, close-location, distance-to-high, volume, volatility, weekday, coin and window angles, no pattern in rising agitated markets is both outside what the map already holds and stable across sampling grids and windows. The one apparent signal, the 3-day return, changes sign with the grid offset and splits 5 to 5 across windows.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
