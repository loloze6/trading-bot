---
line: 7.g patterns
backtest: 133-01_coin-ahead-of-the-market-keeps-its-lead_1d
idea tested: 133-01_coin-ahead-of-the-market-keeps-its-lead
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4254 USD
---
## Findings
- **F1:** On folds B and C the tested 20-day lead over the market predicts nothing about the next 5 days' move against the market. Its signed product with that move averages -0.0002, with t -0.07 and correlation -0.003, over 1,422 cases on 256 days. The quintiles show no order: lowest -0.10 %, highest -0.52 %, middle-high +0.75 %. By year t runs from -1.01 to +0.83, and by coin from -1.72 (ZEC) to +1.53 (BTC).
- **F2:** No regime holds the 20-day lead's effect. Across the nine trend-and-agitation cells the largest |t| is choppy calm at -1.97 (133 cases, 64 days), and it points against the idea. Rising agitated is +0.76 and rising calm +0.35.
- **F3:** A short-term reversal of the lead appears but does not stand out after this many angles. The 5-day lead's z against the next 5-day relative move gives a correlation of -0.077, with a reversal t of 1.90 on 1,638 cases and 293 days. The top quintile of the 5-day lead lags the market by -0.98 % over the next 5 days (t -2.06). It does not hold across coins or years: BTC +0.10 and ETH -0.64 sit against ZEC +2.49, and 2020 reverses (t -0.98) while 2021 is +2.23. The 3-day and 10-day leads show no reversal (t 0.34 and 0.73).
- **F4:** Friday and Saturday are the strongest days for the coins. The day-mean across coins is +54 bps (t 1.75, 207 days) on Friday and +58 bps (t 2.26, 206 days) on Saturday, against -35 to +23 bps on the other weekdays. The Friday-Saturday mean is positive in every year (+29 to +82 bps), every trend (+46 to +61 bps) and every coin (+40 to +86 bps). It is a calendar condition that cannot be graded, and the map already holds it in rising markets (045-01, late-week gain).
- **F5:** The book earns nothing reliable in any regime. Its daily mean by regime at the previous close ranges from -6.9 bps (choppy calm) to +19.1 bps (choppy unknown), and no cell has |t| above 1.54. That matches a Sharpe of 0.22 against holding's 0.55.
- **F6:** The highest quintile of 20-day volatility lags the market by -1.03 % over the next 5 days (t -1.98, 288 cases). The quintile below it leads by +0.80 % (t 1.71), so the pattern is not graded across volatility levels.

## Ideas
- No ideas: I looked at leads over 3, 5, 10, 20 and 60 days, at volatility levels, the nine regimes, coins, years, weekdays and the book's regimes. The 20-day lead's effect is not in folds B and C in any regime. The only patterns near significance (F3: a 5-day relative reversal, t 1.90, with coin and year signs split; F6: high-volatility laggards, t -1.98, not graded) do not stand out from chance after this many tests. The weekday effect (F4) is an ungraded calendar condition that the map already holds.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
