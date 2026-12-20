---
line: 7.b inconclusive
backtest: 133-03.g1_choppy-market-fall-rebounds_1d
idea tested: 133-03.g1_choppy-market-fall-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5430 USD
---
## Findings
- **F1:** The test's main measure points the way the idea predicts but falls short of the bar: +0.184 % a day beyond holding, with t 1.69 over 3184 coin-days on 1574 days. The size is small and unsure: an unusual move of +0.08 % per case (t 0.43, 1241 days, strength 0.022). The total move of +0.24 % is only 0.9 times the 0.28 % cost of a trade.
- **F2:** The gradation the idea claims is clearly in the data. On choppy down days, the next day's excess return rises with the fall measured in 60-day usual moves, with a slope of +1.71 % per usual move (t 6.15, n 834). Down days in every trend show the same, with a slope of +0.79 % (t 5.52, n 3641).
- **F3:** The rebound sits in the largest falls, and the small falls pull the average down. On the explore windows, choppy down days in the deepest fifth of falls gain +1.63 % the next day (t 2.19, 194 cases on 119 days), while the shallowest fifth loses 0.36 % (t -0.96). On held bars, the deepest fifth earns +1.06 % (t 2.06) and the first three fifths earn -0.07 % to -0.35 %.
- **F4:** The effect is a one-day effect. The choppy down-day excess is +0.27 % at 1 day (t 0.75), +0.26 % at 2 days and +0.06 % at 3 days, then turns negative at 5 days (-0.85 %) and 10 days (-4.24 %, t -1.82).
- **F5:** The effect is spread over periods and coins, not held up by one. Every year from 2016 to 2021 is positive at one day (+0.16 % to +0.39 %, all t under 1). The largest choppy falls show a positive next-day excess on 8 of 9 coins (ZEC +3.05 % t 2.82, XRP +1.65 %, BTC +1.47 %, LTC +1.24 %). Each coin has few cases, so the shortfall is power, not a part of the data where the effect is missing.
- **F6:** The test left coins with data unused that could add cases on the same 1-day horizon. ETH, XMR, LINK, UNI, AVAX, SOL, INJ, SUI, TAO and ONDO are available in the folds but were not in the test.

## Ideas
- `133-03.g1.b1_choppy-fall-rebound-more-coins` (from F1, F2, F5, F6): In a choppy market, a down day is followed by a rise over the next day, and the rise is larger the larger the day's fall measured in the coin's usual daily move over the past 60 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
