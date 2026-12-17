---
line: 7.b inconclusive
backtest: 133-01.b1_tested-low-breaks-when-falling_1d
idea tested: 133-01.b1_tested-low-breaks-when-falling
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4004 USD
---
## Findings
- **F1:** The effect points the idea's way but is too small and too noisy for this data to show. Over the full test the short-side unusual 5-day move is +0.57 % (t 1.05, 272 days, 333 cases), only 0.031 of a usual move. On the explore half it is +2.09 % (t 1.81, 76 days, 82 cases), with the same sign at 1 day (+0.62 %, t 1.56) and 3 days (+1.18 %, t 1.39).
- **F2:** The grading the idea claims is not in the data. On the explore half, lows tested 3, 4 and 5 or more times give 5-day unusual moves of −0.96 % (t −0.41, 15 cases), +0.10 % (t 0.04, 11 cases) and +1.49 % (t 1.20, 7 cases). Lows tested once or twice give +2.51 % (t 1.08, 19 cases) and +5.92 % (t 3.00, 27 cases). The Spearman correlation of the recomputed test count with the move is −0.06.
- **F3:** The test's own forecast could not grade the cases either. It sits at its cap of 20 in at least 75 % of cases (median 20, first quartile 20), so step 5's upper/lower split returned no value. By forecast tercile, the top third gives +0.46 % (t 0.22) against +3.56 % (t 1.88) for the bottom third.
- **F4:** The effect grows with how sharply the price fell into the low over the past 5 days. In the deepest-fall tercile (mean 5-day return −5.8 %) the unusual move is +4.03 % (t 2.60, 26 cases), and +4.85 % (t 2.40) in the middle tercile (−2.6 %). In the shallowest tercile (−1.0 %) it is −1.35 % (t −0.78). The Spearman correlation of the past 5-day return with the 5-day unusual move is −0.35.
- **F5:** The coin's own rise drowns the unusual move, and the effect is uneven across years and coins. The normal drift against the short is −0.58 % per case, leaving a total move of −0.01 % against a trade cost of 0.33 %. The book's Sharpe is −0.23. By year the move runs from +8.7 % (t 3.48) in 2018 to −3.1 % (t −1.63) in 2016. By coin it runs from +2.97 % (XRP, t 2.34) to −2.13 % (XMR, t −0.62).
- **F6:** The test used about half the coins with data. Of its brief's twelve coins, only LTC, ETH, XMR and XRP span many windows, and ALGO, CRV, FIL, GRT and LDO cover at most 4 explore windows each. BTC, ZEC, ADA, LINK, TRX, UNI, AAVE, SOL, INJ, NEAR, SUI, TAO and ONDO are available and were not used.

## Ideas
- `133-01.b1.b1_fast-drop-through-tested-low` (from F2, F3, F4): When a coin's price comes back down to a low it has bounced from several times over the past 90 days, it falls over the next 5 days, and the sharper its fall into that low over the past 5 days, the larger the fall, only while the coin is in a falling market.
- `133-01.b1.b2_tested-low-more-coins` (from F1, F6): When a coin's price comes back down to a low it has bounced from several times over the past 90 days, it falls over the next 5 days, and the more often that low has been tested before, the larger the fall, only while the coin is in a falling market.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
