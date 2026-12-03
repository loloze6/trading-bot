---
line: 7.b inconclusive
backtest: 063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues_1d
idea tested: 063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.2307 USD
---
## Findings
- **F1:** The tested slope points the predicted way but is too noisy to clear the bar. On the explore half's own 5-day grid, rising calm cases with a positive forecast give a slope of +0.0035 with t 1.55 on 114 cases. Step 5 gives +0.0019 with t 1.87 on 333 cases over 187 days. The total move of +1.51 % per case is 5.3 times the 0.29 % trade cost.
- **F2:** The sign is the same wherever there are cases to measure, so the problem is too few cases, not an effect that comes and goes.
- **F3:** Only 5 coins carry the record's explore half (BTC, ETH, XMR, XRP, ZEC), and ZEC has just 7 cases. DOT, GRT, ATOM and ALGO are not in the data, and rising calm covers only 13 % of the coins' days. Eleven more coins with daily data are unused: LTC, ADA, LINK, UNI, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO.
- **F4:** The effect is graded at the top but flat in the middle. In rising calm, 5-day excess returns by quintile of the swing-scaled 5-day rise are +1.1 %, +1.4 %, −1.5 %, −0.3 % and then +6.3 % (t 2.11, 32 cases) in the strongest quintile. At 10 days the terciles rise steadily: −1.0 %, +1.2 %, +6.5 %.
- **F5:** More cases sharpen the same effect. On the 1-day grid, the slope on the forecast reaches t 2.54 on 564 cases. In rising calm the raw slope (+0.024, t 1.49) is larger than in rising agitated (+0.013, t 1.29) and choppy agitated (−0.010, t −0.47), as the brief predicts.

## Ideas
- `063-01.d2.e1.e1.e1.e2.e2.e2.b1_calm-five-day-rise-more-coins` (from F1, F2, F3, F5): In a rising, calm market, the larger a coin's rise over the past 5 days measured in its usual daily swing, the larger its rise over the next 5 days beyond its normal drift.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
