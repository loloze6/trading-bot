---
line: 7.b inconclusive
backtest: 133-07_high-funding-demand-persists_1d
idea tested: 133-07_high-funding-demand-persists
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.5046 USD
---
## Findings
- **F1:** The test's result is on the side the idea predicts but short of the bar: pooled slope +0.00065 with day-clustered t 1.33 on 3,264 cases over 306 days, an unusual move of +0.49 % per case (t 1.32, 1,046 days) and a strength of only 0.029 of the coin's usual 7-day move of 14.33 %, so the effect is small against the noise.
- **F2:** On the explore half the 7-day excess return rises across the forecast quintiles: the two lowest quintiles (mean forecast -10.9 and -7.3) give -2.03 % (t -1.22) and -1.92 % (t -1.42), the middle gives -0.34 %, and the two highest (mean forecast +2.5 and +16.4) give +1.97 % (t 1.20) and +2.32 % (t 0.91), 108 to 109 cases each, so the sign is consistent but no single group is sure.
- **F3:** The slope is positive at every horizon read on the explore half: 1 day +0.00020 (t 0.70, 3,867 cases), 3 days +0.00054 (t 0.72, 1,273), 7 days +0.00133 (t 0.63, 544) and 14 days +0.00237 (t 0.49, 256), so no other horizon makes it clear.
- **F4:** The effect is spread thinly rather than concentrated. At 7 days the slope is positive on 8 of the 9 coins with enough cases (t from 0.20 to 0.95; LTC -0.00074, t -0.32), positive in every trend (choppy t 0.64, falling 0.42, rising 0.52) and in both agitation states (agitated t 0.41, calm 0.41).
- **F5:** The effect is also uneven across the explore windows: w15 (2020) has slope -0.0024 (t -0.67), w16 -0.0002 (t -0.05), w17 +0.0067 (t 1.25) and w18 -0.0004 (t -0.21), each with only 17 days. The explore half covers about 68 independent 7-day days per coin, so the test is short of independent days, not narrowed to the wrong place.
- **F6:** No single regime, side or forecast size holds the effect clearly. The long and short sides give t -0.23 and +0.52, and the |forecast| terciles give t 1.19, 1.78 and 0.30. Narrowing the idea would only leave fewer cases. The tested coins also include FIL, BCH, ATOM and ALGO, which are outside the workflow's coin set, while 11 coins with funding from 2020 that this test did not use (BTC, ETH, ADA, LINK, TRX, UNI, AVAX, SOL, SUI, TAO, ONDO) are available.

## Ideas
- `133-07.b1_funding-above-average-persists-wider` (from F1, F2, F3, F4, F6): The further a coin's average funding rate over the last day sits above its own average over the past 90 days, the more its price rises over the next 7 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
