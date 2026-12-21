---
line: 7.b inconclusive
backtest: 133-03_small-trade-burst-move-reverts_1d
idea tested: 133-03_small-trade-burst-move-reverts
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.7326 USD
---
## Findings
- **F1:** The step-5 result points the way the idea predicts but stays short of the bar: the mean directed 2-day excess return is +0.32 % per case with t 1.55 (3130 cases on 1607 days), a strength of only 0.037 of a usual 2-day move (7.74 %), and the grading check fails (correlation between |forecast| and the outcome is -0.012).
- **F2:** The effect depends on the side. After a down day on a small-trade burst, the coin bounces: long cases gain +0.93 % over 2 days (t 1.48, 493 cases, 343 days) and +0.63 % over 1 day (t 1.32). After an up day the move continues instead of reversing: short cases lose -0.58 % over 2 days (t -0.88, 560 cases) and -3.31 % over 5 days (t -2.45, 546 cases, 368 days).
- **F3:** The result varies across the data. By coin it runs from CRV +2.83 % (t 1.43) and TRX +1.36 % (t 1.31) down to XRP -1.09 % and GRT -1.73 %. The early windows w5 to w9 are all negative (w5 -5.87 %, w6 -5.38 %), while w10 to w18 are mostly positive (w14 +2.34 %, t 2.62; w18 +1.66 %, t 1.55). With this much dispersion, a small mean cannot be told from 0.
- **F4:** The grading shows partly, on the long side only. By tercile of the raw burst value, the 2-day long bounce is -0.09 %, +1.43 % and +1.43 % (correlation +0.064). By tercile of the day's fall it is -0.16 %, +1.59 % and +1.36 %. On the short side the terciles do not order (-0.03 %, -1.83 %, +0.12 %).
- **F5:** Per case, the total move of +0.30 % is 0.9 times the 0.34 % cost of a trade, so the book loses (Sharpe -0.81, yearly -26.7 %). Only a larger move per case, such as the long side's +0.93 % in F2, could cover the cost.

## Ideas
- `133-03.b1_small-trade-burst-reverts-more-coins` (from F1, F3): A coin's one-day move made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is partly given back over the next 2 days. The bigger the jump in trade count together with the drop in average trade size, the larger the retracement.
- `133-03.b2_small-trade-sell-off-rebounds` (from F2, F4, F5): A coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is partly given back over the next 2 days. The bigger the fall, the jump in trade count and the drop in average trade size, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
