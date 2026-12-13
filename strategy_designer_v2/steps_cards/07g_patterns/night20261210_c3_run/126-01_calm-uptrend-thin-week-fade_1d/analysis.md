---
line: 7.g patterns
backtest: 126-01_calm-uptrend-thin-week-fade_1d
idea tested: 126-01_calm-uptrend-thin-week-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4128 USD
---
## Findings
- **F1:** The tested situation does not grade the move. In rising calm markets, on the non-overlapping 2-day grid, the coin's 7-day volume against the 30 days before shows no relation to the next 2 days' excess return. Spearman is 0.015 over 529 cases, and the thinnest quintile returned -0.36 % against +0.80 % for the heaviest (t 1.10 heaviest minus thinnest). At 5 days the result is the same: rho 0.010, t 1.28, 198 cases. This agrees with step 5's main t of -0.67.
- **F2:** A single day's volume does line up with the next 2 days. The day's volume against its prior 30-day mean has Spearman 0.095 with the next 2 days' excess return (556 cases). The lightest-volume quintile returned -1.38 % excess and the heaviest +1.59 % (Welch t 3.45). This is the strongest of the 22 two-day readings, but the middle quintiles are not ordered (+0.96, -1.03, -0.10), so the grading is weak.
- **F3:** Distance below the recent high grades the next days, but this pattern is already held.
- **F4:** In rising calm markets, 2-day excess returns starting Saturday or Sunday averaged -0.58 % against +0.14 % on other days (208 and 513 cases, Welch t -1.19). This cannot be told from chance.

## Ideas
- `126-01.g1_calm-uptrend-quiet-day-fade` (from F2, F1): In a rising, calm market, the lighter a coin's volume on a single day against its own average daily volume of the 30 days before, the further its price falls over the next 2 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
