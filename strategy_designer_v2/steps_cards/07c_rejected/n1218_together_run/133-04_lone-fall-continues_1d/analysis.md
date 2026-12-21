---
line: 7.c no effect
backtest: 133-04_lone-fall-continues_1d
idea tested: 133-04_lone-fall-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4137 USD
---
## Findings
- **F1:** The tested lone fall does not continue at any horizon; on non-overlapping grids with drift removed, its continuation is -0.05 % over 1 day (t -0.17, 844 cases), -0.84 % over 3 days (t -0.60, 292), -0.84 % over 5 days (t -0.55, 167) and -0.90 % over 10 days (t -0.33, 89), so the slight tilt is toward a rebound.
- **F2:** The depth relation also fails. Among 5-day lone-fall cases, the deepest third moved -4.87 % against drift (t -1.36, 28 cases), while the middle and shallow thirds rose +2.28 % (t 0.92) and +1.72 % (t 0.72). Step 5's slope on |forecast| was -0.00098.
- **F3:** Lone falls reverse while the coin's trend is falling. Their continuation is -4.81 % over 5 days (t -1.96, 48 cases on 39 days) and -7.50 % over 10 days (t -1.94, 24 cases), against +0.48 % in a rising trend (t 0.21, 69 cases). In round 1's grid the falling-trend lone falls rose +6.17 % against drift over 5 days (t 1.76, 15 cases).
- **F4:** Lone falls continue only while the trend is choppy, and only over 3 days: +2.15 % (t 2.10, 63 cases on 47 days). The same cases show +1.84 % over 5 days (t 0.92, 33 cases).
- **F5:** Broad moves carry on rather than being given back, the opposite of the brief's first claim. Over 5 days, moves shared by more than two thirds of the other coins went back by -1.68 % (t -1.70, 898 cases on 245 days). Broad falls alone went back by -2.33 % (t -1.93, 441 cases on 127 days), so they kept falling against drift.
- **F6:** Broad moves carry on most in a rising trend: -4.00 % reversal over 5 days (t -2.07, 312 cases on 141 days). In a choppy trend they reverse slightly instead: +0.96 % (t 0.71, 195 cases).
- **F7:** Coin by coin, the 5-day lone-fall result is spread around zero, with one exception. DOGE continued -7.60 % against drift (t -3.06, 18 cases), against AAVE +9.08 % (t 1.29) and TRX +2.52 % (t 0.64). So the tested effect, where present, belongs to one coin rather than the theme.
- **F8:** The size cannot pay the cost: the unusual move is +0.00 % per 5-day case (t 0.00, 1630 cases), against 0.33 % per trade. The total move is -0.71 %, which is the coin's drift in the short direction.

## Ideas
- `133-04.c1_lone-fall-rebounds-falling` (from F3, F1, F2): When a coin has fallen over the last 3 days while the other coins of the run were split or mostly rose, in a falling market, it rebounds over the next 5 days. The rebound is larger the deeper its 3-day fall and the smaller the share of coins that fell with it.
- `133-04.c2_lone-fall-continues-choppy` (from F4, F1): When a coin has fallen over the last 3 days while the other coins of the run were split or mostly rose, it keeps falling over the next 3 days, only while the market is choppy. The further fall is larger the deeper its 3-day fall and the smaller the share of coins that fell with it.
- `133-04.c3_broad-fall-continues` (from F5, F6): When a coin has fallen over the last 3 days together with most of the run's other coins, it keeps falling over the next 5 days. The further fall is larger the larger the share of coins that fell with it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
