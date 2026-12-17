---
line: 7.g patterns
backtest: 133-01.b1.b1_fast-drop-through-tested-low_1d
idea tested: 133-01.b1.b1_fast-drop-through-tested-low
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4591 USD
---
## Findings
- **F1:** Across all non-overlapping 5-day grid cells, falling calm is the only regime whose excess 5-day return is reliably below the coin's own drift: -2.98 % mean, median -2.24 %, clustered t -3.52, 245 cases. It is not graded by the prior move (Spearman rho of the 5-day z-move against the next 5 days +0.05, p 0.43; low z5 tercile -4.75 %, high z5 tercile -3.21 %). It is not steady over time either: +4.05 % in 2020 on 18 cases, and only 40 to 43 % of windows negative within a tercile. So it is a regime-level drift, and the map already holds it with 8 falling-calm short strategies.
- **F2:** The tested situation, a falling coin back at a swing low after a 5-day fall, shows no wear-out grading by the number of touches. Excess 5-day returns are -1.33 % (t -0.88, n 44) at 1 touch, -0.50 % (n 13) at 2 and -8.33 % (n 5) at 3. The short direction is right on average but no bucket stands out from chance.
- **F3:** Breaks below a 90-day swing low in falling markets grow larger with more prior touches (-2.04 % at 1 touch with n 14, -8.68 % at 2 with n 3, -13.48 % at 3 with n 1). With 4 cases beyond one touch, this cannot be told from chance.
- **F4:** In the mirror, rising coins back at a swing high after a 5-day rise continue strongly at 1 touch (+11.20 %, t 2.07, n 59). They fade as touches grow: +4.42 % at 2 (n 21), -3.58 % at 3 (n 4), -10.07 % at 4+ (n 2). Much-tested highs held rather than broke, which is against the brief, but the many-touch buckets hold only 6 cases.
- **F5:** The book's trades lose most where its forecast is smallest: net -2.32 % per trade (t -1.49, n 44) in the smallest third of the entry forecast, against +0.68 % in the middle and largest thirds (t 0.67 and 0.42).
- **F6:** The book's result rests on its tails. Its 2,173 daily returns sum to +0.143. The best 1 % of days add +0.533 and the worst 1 % subtract -0.376, so the other 98 % of days sum to about -0.01.
- **F7:** Weekday and other cuts show nothing beyond what so many looks would produce. In falling markets, the next-day excess is +0.63 % on Thursday (t 2.31, about 406 cases) and -0.39 % on Saturday (t -2.12). Across about nine regime-by-variable correlations of the next 5 days against the 5-day move, 20-day move and 20-day range position, none reaches p < 0.09.

## Ideas
- No ideas: Across touches near lows and highs, breaks of tested levels, regimes by 5-day-move quintile, weekdays, trades by forecast size and the book's tails, nothing stands out beyond chance. The one strong pattern, weakness in falling calm markets, is an ungraded regime drift that the map already holds with 8 falling-calm short strategies, and the brief's wear-out grading appears only in buckets of 1 to 5 cases.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
