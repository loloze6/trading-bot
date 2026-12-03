---
line: 7.b inconclusive
backtest: 097-02.b1_peak-drop-extends-more-coins_1d
idea tested: 097-02.b1_peak-drop-extends-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3690 USD
---
## Findings
- **F1:** The slope on the idea's side (step 5's t of -1.85) comes from the cases with no drop at all, not from the depth of the drop. On the 10-day grid, cases at their 5-day closing high earned an excess of +6.7 % (47 cases), against -1.9 % for the cases below the high (88 cases). Among the cases with a drop above 0 alone, the slope's t is +0.38, and its sign is not the idea's.
- **F2:** The effect is not graded with the depth of the drop at 10 days. Bins of the drop in ranges give excess returns of +2.1 % (0 to 0.5, 31 cases), -5.1 % (0.5 to 1, 24 cases) and +4.1 % (1 to 2, 19 cases). The quartiles run +1.5 %, +9.7 %, -7.5 % and +0.4 %, from the smallest drop to the deepest. The rank correlation is -0.10 (p 0.23).
- **F3:** Other horizons and peak lengths do not give a clear answer. Over all cases, the slope's t is -0.18 at 3 days, -1.69 at 5, -1.13 at 10, -1.95 at 15 and -0.29 to -1.00 at 20 days. At 15 days, among cases with a drop above 0, the t is only -1.29 to -1.63 (51 to 55 cases). With 10- or 20-day peaks instead of 5, every 10- and 20-day t stays between -1.5 and +1.2.
- **F4:** The sign of the slope changes between periods and coins at 10 days. By window, the t is +4.10 in w14 (10 cases) and -1.59 in w16 (41 cases). By year, it is +1.27 in 2020 (25 cases) and -1.32 in 2021 (63 cases). By coin, it is +0.93 on ETH, against -0.42 to -1.74 on the other coins. No coin or year reaches -2.
- **F5:** The size is too small to trade and too unsure to tell from 0. The unusual move is +1.59 % per case over 10 days, with a t of 1.33 over 253 days. The coin's drift in the short direction is -1.47 %. That leaves a total move of +0.12 %, which is 0.4 times the 0.29 % cost of one trade. The book had a Sharpe of -0.51 and a yearly return of -38.6 %.
- **F6:** More data is not available. The test already used every coin with data (19) in all four folds, A to D.

## Ideas
- No ideas: the theme's effect is not in the data. The few-day drop does not grade the fall that follows at any horizon from 3 to 20 days or with any peak length from 5 to 20 days (F2, F3). The weak slope comes only from coins at their recent high keeping on rising (F1). It changes sign between windows, years and coins (F4). The test already used all the data there is (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
