---
line: 7.b inconclusive
backtest: 063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days_1d
idea tested: 063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2110 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: on the plan's grid the slope of the 5-day excess return on the forecast is +0.00087 with a day-clustered t of 1.55 (583 cases, 272 days), the top third beats the bottom third by +2.1 %, and the unusual move is only +0.49 % per case (t 0.91), a strength of 0.026.
- **F2:** The slope is positive on every coin of the explore half, but no single coin is clear: BTC +0.0002 (t 0.28, 71 cases), ETH +0.0014 (t 0.83, 61), XMR +0.0016 (t 0.91, 22), XRP +0.0045 (t 0.80, 22) and ZEC +0.0084 (t 1.46, 12).
- **F3:** The slope is also positive in every year with enough cases: 2016 (t 0.90, 18 cases), 2019 (t 2.10, 27), 2020 (t 0.50, 97) and 2021 (t 0.97, 43); 2017 and 2018 hold only 1 to 2 cases in rising calm.
- **F4:** The graded effect shows mainly at the extremes and is not monotone in between. The largest-|forecast| tercile has +4.4 % mean 5-day excess after up days (38 cases) against −2.2 % after down days (25 cases). By quintile, the excess runs −0.7 %, 0.0 %, +2.6 %, −0.9 % and +4.4 %, with a standard deviation of 9 % to 21 % per case, so a few large moves drown it.
- **F5:** The plan's 5-day horizon is where the effect shows; at 1 day the slope is flat (t 0.12, 956 cases), at 3 days it is slightly negative (t −1.65, 314 cases), and at 10 days it is positive but thinner (t 0.72, 94 cases).
- **F6:** Both sides of the day point the same way: the slope within down days is +0.0041 (t 1.94, 86 cases) and within up days +0.0038 (t 1.35, 102 cases). The idea is a small, consistent continuation that is too small for these cases to separate from noise.
- **F7:** The rising-calm regime holds only 13 % of the coins' days, and the explore half carries only 5 of the 12 tested coins. More coins from the available data (LTC, ADA, LINK, SOL, AVAX, UNI, NEAR, INJ, SUI, TAO, ONDO, besides those tested) would add cases where too few is the problem. The per-case total move of +0.55 % is 1.9 times the 0.29 % cost of a trade.

## Ideas
- `063-01.d2.e1.e1.e2.e2.e1.b1_signed-swing-day-more-coins` (from F1, F2, F3, F6, F7): In a rising, calm market, the larger a coin's one-day return in units of its 30-day daily swing, the larger its rise over the next 5 days beyond its normal drift, with a deep fall day followed by the smallest rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
