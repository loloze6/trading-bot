---
line: 7.b inconclusive
backtest: 097-01_agitated-rise-sharp-fall-continues_1d
idea tested: 097-01_agitated-rise-sharp-fall-continues
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3810 USD
---
## Findings
- **F1:** Step 5's result points the idea's way but falls short of the bar: the mean unusual 10-day move per short case is +1.32 % (t 1.22, 360 cases on 251 days, strength 0.060 of a usual 15.04 % move), and the deeper half of |forecast| does 1.74 % worse than the shallower half (supporting check failed), so the effect is weak and its grading reverses.
- **F2:** The grading the idea claims is absent at every horizon tried: the Spearman correlation between the 3-day fall in usual moves and the unusual move is 0.016 at 2 days, 0.000 at 3 days, 0.007 at 5 days and 0.111 at 10 days (p 0.46). At 10 days the deepest quartile of falls gives -0.35 % (12 cases), against +11.3 % for the third quartile. By forecast tercile the deep third gives -0.59 % (t -0.25, 36 days), the middle third +4.83 % (t 1.65, 44 days) and the shallow third -0.27 % (t -0.08).
- **F3:** The positive mean comes from two coins. On 10-day signal cases XRP gives +11.3 % (t 1.80, 14 cases) and ZEC +5.0 % (t 0.82, 17 cases). BTC gives -0.25 % (t -0.12, 59 cases), ETH -1.78 % (t -0.52, 22) and XMR -0.68 % (t -0.16, 21). The effect is mixed by coin, not lasting across them.
- **F4:** The market's own rise drowns the effect. A short on every 10-day grid cell in rising agitated has an unusual move of -1.10 % (t -0.38, 80 days) and a total move of -3.97 %, and -6.8 % after the strongest prior 20-day rises. The signal improves on that by about 2.4 %, but its total move is only -0.14 % per case against a 0.29 % trade cost (-0.5 times).
- **F5:** No other horizon shows the effect more clearly. On non-overlapping grids in the regime, after any 3-day fall, the mean unusual move is +0.01 % at 2 days (t 0.02, 165 days), -0.07 % at 3 days (t -0.06), +1.41 % at 5 days (t 0.82, 60 days) and +0.12 % at 10 days (t 0.03, 30 days).
- **F6:** The test saw few coins. In the explore half only BTC (16 windows), ETH (11), XMR (7), ZEC (7), XRP (6) and ADA (1) ran in the regime. CRV, GRT and ALGO are not in the data. LTC (all folds), LINK, SOL, AVAX, UNI, AAVE, NEAR, DOGE, TRX, INJ, SUI, TAO and ONDO are available and could add rising agitated cases.

## Ideas
- `097-01.b1_sharp-fall-continues-more-coins` (from F1, F3, F6): In a rising, agitated market, the deeper a coin's 3-day fall, measured against its usual daily move over the past 20 days, the further the coin keeps falling over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
