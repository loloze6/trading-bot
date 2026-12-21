---
line: 7.b inconclusive
backtest: 134-02.b1_agitated-deep-fall-next-day-rise_1d
idea tested: 134-02.b1_agitated-deep-fall-next-day-rise
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.2346 USD
---
## Findings
- **F1:** The tested result points the way the idea predicts but falls short of the bar: on agitated falls the next-day excess return is +0.43 % (t 1.64, 1,385 cases, explore half), against the full test's slope t of 1.15 on 4,479 cases. The size is also small: an unusual move of +0.13 % per case (t 0.71) is 0.030 of a usual move, and the total move of +0.26 % only equals one trade's cost of 0.28 %.
- **F2:** The grading is not monotone. In the agitated regime the next-day excess by fall depth runs +0.27 % (z −0.75 to 0, t 0.95), +0.70 % (−1.5 to −0.75, t 1.36), +0.57 % (−2.5 to −1.5, t 0.74) and +2.34 % (below −2.5, t 0.97). The deepest bins hold only 117 and 20 cases, so the steepest part of the slope rests on few days.
- **F3:** The effect sits in the non-rising trends and is absent in the rising one. Agitated falls earn +0.96 % next day in choppy (t 1.81, naive slope t 2.42, 274 cases) and +0.93 % in falling (t 1.94, 215 cases), but +0.15 % in rising (t 0.50, slope ≈ 0). Rising holds 896 of the 1,385 cases (65 %), so its zero effect dilutes the test.
- **F4:** The effect is spread thinly across coins and periods. The mean is positive on 5 of 7 coins (LTC +0.74 %, t 2.23; BTC +0.35 %, t 1.41; ADA, XRP and ZEC +0.57 to +0.65 %) and negative on ATOM (−0.18 %) and DOGE (−1.19 %, 42 cases). It is positive in 10 of 15 windows, with only w14 reaching t 2.37.
- **F5:** The bar the test missed is a question of evidence, not of sign: every per-coin and per-trend reading in the predicted direction has t between 0.5 and 2.2. More of the available data is unused. The plan's coins ATOM, LDO and GRT have few or no windows here, while ETH, XMR, LINK, UNI, AVAX, SOL, INJ, SUI, TAO and ONDO have daily bars and were not tested.

## Ideas
- `134-02.b1.b1_agitated-deep-fall-more-coins` (from F1, F4, F5): In an agitated market, the deeper the last day's fall against the coin's 20-day standard deviation of daily returns, the larger the coin's rise over the next day.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
