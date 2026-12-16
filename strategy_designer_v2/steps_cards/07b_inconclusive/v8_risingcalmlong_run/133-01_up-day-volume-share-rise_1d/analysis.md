---
line: 7.b inconclusive
backtest: 133-01_up-day-volume-share-rise_1d
idea tested: 133-01_up-day-volume-share-rise
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 1
cost: 0.3765 USD
---
## Findings
- **F1:** In rising calm, the explore half's raw up-day volume share has a positive slope on the excess return at every horizon (1 day t 1.17, 3 days t 2.76, 5 days t 2.05, 10 days t 3.04, 20 days t 2.02), but only on 201 independent grid cases; the clipped forecast on the same cases gives a 5-day t of 1.57. The effect is on the idea's side and too thin to clear the bar, which matches step 5's slope t of 1.33 on 616 grid bars.
- **F2:** Over all regimes the same share has a 5-day slope of 0.090 with t 3.25 on 1,345 grid cases. The effect shows clearly once the sample grows, so the rising calm test is held back by its number of cases, not by a sign change.
- **F3:** The effect is mixed across the data, which keeps the t short. By coin, XRP has t 2.42 (19 cases), BTC t 1.43 (76) and ETH t 1.58 (71), while BCH has t -1.09 (12) and ZEC t -0.70 (21). By year, 2016 has t 1.09 and 2020 t 1.08, while 2019 has t -1.36 and 2021 t -0.60. The 5-day quintiles do not rise in order (excess +2.9 % in the second quintile, -0.4 % in the fourth, +5.4 % in the top).
- **F4:** The share moves with the coin's own 20-day return (correlation 0.65). With that return beside it, the share's 5-day slope falls to t 1.13 and the return's slope is t 0.63. On this small sample the two cannot be told apart, so the brief's second refutation test needs more cases to answer.
- **F5:** The size is positive but uncertain: an unusual move of +0.84 % per case over 5 days (strength 0.065, t 1.09 over 267 days, 348 cases) and a total move of +1.74 %, against a cost of 0.32 % per trade. The book is not blocked by cost; the result is short of evidence, not of size.
- **F6:** The backtest ran on only 7 of the brief's coins (BTC, ETH, XRP, ZEC, BCH, DOGE, ATOM), and rising calm covers only 12 % of their coin-days. The data available holds 19 coins on daily bars across folds A to D, including LTC, XMR, ADA, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO and ONDO, so more rising calm cases can be tested.

## Ideas
- `133-01.b1_up-volume-share-more-coins` (from F1, F2, F5, F6): In a rising calm market, the larger the share of a coin's last 20 days of volume that traded on its up days, the more its price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
