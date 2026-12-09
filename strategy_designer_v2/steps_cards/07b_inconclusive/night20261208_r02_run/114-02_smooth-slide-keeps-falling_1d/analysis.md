---
line: 7.b inconclusive
backtest: 114-02_smooth-slide-keeps-falling_1d
idea tested: 114-02_smooth-slide-keeps-falling
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4046 USD
---
## Findings
- **F1:** Step 5's main measure is on the side the idea predicts but short of the bar: 0.0123 with t 1.10 on 1105 negative-forecast cells over 207 days. The idea's size points the same way, an unusual move of +1.60 % per case over 14 days (0.063 of a usual move, t 2.00 over 627 days), so the effect is small rather than absent.
- **F2:** The supporting check failed (larger-forecast half minus smaller half -0.0109) because the grading is noisy, not reversed. In the explore half, the forecast quintiles give short-side excess returns of -1.0 %, +4.5 %, +0.6 %, -2.7 % and +6.1 % (75 cells each), so the strongest quintile is the best but the middle ones scatter.
- **F3:** Smoothness works mainly by separating out the jumpiest falls. Over 14 days, falls in the jumpiest quarter of the efficiency ratio return -3.3 % short-side excess (t -0.91, 76 cells), against +0.7 %, +2.8 % and +2.4 % for the three smoother quarters. The rank correlation of the forecast with the outcome is +0.12 at 14 days, +0.06 at 28 days and -0.02 at 7 days.
- **F4:** The effect is drowned by coin- and period-specific noise rather than living in one clean part of the data, so no narrower idea is supported. By trend regime, choppy cells earn +3.9 % (t 1.23, 93 cells), rising +5.2 % (t 1.25, 104) and falling -1.5 % (t -0.50, 154). By coin, DOGE carries +21.9 % (t 5.16, 18 cells) while ATOM is -5.5 % (t -1.07, 24). The 18 windows split roughly 11 positive to 7 negative.
- **F5:** The explore half holds only 374 negative-forecast cells. Across ordinary days, each case is a 1.6 % edge against a 20 % usual move over 14 days. At that noise ratio this many cases cannot reach t 2, so the remaining question is sample size. The data has more coins (ETH, ADA, LINK, UNI, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO) than the test used.

## Ideas
- `114-02.b1_smooth-slide-more-coins` (from F1, F2, F5): The more a coin has fallen over the past 28 days and the more smoothly it fell, its net 28-day loss being a larger share of the sum of its daily moves in either direction, the more it keeps falling over the next 14 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
