---
line: 7.g patterns
backtest: 094-01_falling-market-low-close-continuation_1d
idea tested: 094-01_falling-market-low-close-continuation
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4129 USD
---
## Findings
- **F1:** The tested effect is absent at the case level. The short-direction unusual move is +0.12 % per case over 3 days (t 0.45, 1107 days, 3225 cases), or 0.007 of the coin's usual 9.13 % move. The total move is −0.14 %, against a trade cost of 0.32 %.
- **F2:** The effect is not graded either. On the explore windows, in falling coins on the 3-day grid, down days closing in the lowest quarter of their range moved −0.45 % against the coin's drift (t −0.41, 122 days, 260 cases). Down days closing in the 0.5–0.75 band moved −3.05 % (t −2.44, 115 days, 170 cases). Step 5's deep-minus-shallow difference is −0.13 %.
- **F3:** The book loses at every forecast strength. Mean net trade results by entry-forecast quartile are −1.49 %, −1.17 %, −0.71 % and −0.83 % (about 420 trades each), and the strongest short forecasts lose the most.
- **F4:** The broader falling-market grid shows no edge on its own. Falling cells average −0.03 % against drift (t −0.05, 353 days, 1093 cases) and non-falling cells +0.02 % (t 0.03, 574 days).
- **F5:** The past 5-day move shows a weak continuation slope in falling, low-volatility cells (beta 0.14 per unit of 5-day z, t 2.48, 219 days, 521 cases). It is absent in falling, high-volatility cells (beta −0.00, t −0.05, 162 days). It is not significant in falling cells overall (t 1.50, 305 days), and it flips sign from window to window, from w10 at t −3.27 to w7 at t +2.08.
- **F6:** No other angle stands out once the number of tests is counted. The best other readings are:

## Ideas
- No ideas: About 60 groupings were examined: close location by day direction, past 1-, 3-, 5-, 10- and 20-day moves, volatility level, weekday, year, coin, window and forecast strength. Two cells (t −2.44 and t 2.48) are expected by chance at that count, and neither is graded or stable across windows (F2, F5). The one with a direction, falling calm continuation, sits in the falling calm short cell, which the map already holds with 11 strategies, so nothing here stands out enough to propose.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
