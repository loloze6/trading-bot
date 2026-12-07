---
line: 7.b inconclusive
backtest: 110-03.e2_clustered-new-highs-continue_1d
idea tested: 110-03.e2_clustered-new-highs-continue
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4935 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: the slope is +0.0015 with t 1.27 on 299 rising-calm grid cases (176 with forecast > 0), and the cases with forecast > 0 gain +1.14 % over holding. The size is +0.69 % per case (0.027 of a usual 16.91 % move), with t 0.45 over 109 days.
- **F2:** On the explore half the effect is too small and too noisy for this sample. At 10 days the slope t is 0.80 (139 cases). The count's Spearman correlation with the excess return is -0.06 (p 0.49), and winsorising the returns at 5/95 % turns the raw-count slope t to -0.17. A few large moves carry the positive slope.
- **F3:** The effect is a little clearer at shorter horizons and gone at longer ones. The forecast's slope t is 1.44 at 3 days (467 cases) and 1.53 at 5 days (277 cases). It is 0.80 at 10 days (139 cases) and -0.45 at 20 days (69 cases).
- **F4:** The grading is not monotonic. At 5 days, counts of 1-2 new highs lose -1.26 % against holding (49 cases, 35 % up). Counts of 3-4, 5-7 and 8+ gain +1.87 %, +2.03 % and +2.36 %. But at 10 days the 1-2 bucket is -3.4 % and the 8+ bucket only +0.8 % with a median of -7.7 %.
- **F5:** The effect is mixed across coins, so no single part of the data shows it clearly. At 10 days the correlation is +0.26 on XRP (13 cases) and +0.13 on ETH (42 cases). It is -0.02 on BTC (44 cases), -0.31 on LTC (15 cases) and -0.37 on BCH (9 cases).
- **F6:** The cases are few because the regime is rare. Rising calm covers 11 % of the coins' days, and only 139 of 1,078 explore-half 10-day grid cells across regimes are in it. Coins available in the workflow's data but not tested (ADA, LINK, SOL, AVAX, XMR, TRX, UNI, AAVE, INJ, NEAR, SUI, TAO, ONDO) would add cases.

## Ideas
- `110-03.e2.b1_clustered-highs-more-coins` (from F1, F2, F6): In a rising, calm market, the more of its last 20 days a coin has closed at a new 60-day closing high, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
