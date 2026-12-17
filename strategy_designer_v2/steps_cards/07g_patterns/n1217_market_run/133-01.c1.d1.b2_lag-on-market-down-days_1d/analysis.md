---
line: 7.g patterns
backtest: 133-01.c1.d1.b2_lag-on-market-down-days_1d
idea tested: 133-01.c1.d1.b2_lag-on-market-down-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3951 USD
---
## Findings
- **F1:** In the agitated regime, on days the market's one-day move was down, the coin's next-day excess return rises step by step with how far the coin lagged the market (gap in units of its usual gap, quintiles from the largest lag): +1.82 % (t 3.07, 172 cases, 132 days), +0.97 % (t 1.62), +0.23 %, +0.33 %, +0.72 %, so the largest lag beats the smallest by about 1.1 points.
- **F2:** The same top-lag quintile in the agitated regime, with the market's sign ignored, earns +1.03 % the next day (t 2.87, 400 cases, 313 days). It points the same way in 2017 (+1.97 %), 2019 (+0.24 %), 2020 (+0.82 %, t 1.76) and 2021 (+1.42 %, t 2.54), and against it only in 2018 (-2.70 %, 20 cases).
- **F3:** In the calm regime the lag carries no reversal: the top-lag quintile earns -0.23 % (t -0.87, 475 cases), and every calm quintile is slightly negative (-0.23 % to -0.48 %). The reversal of the tested idea lives in agitation, not in the rising trend: the rising top-lag quintile earns only +0.72 % (t 2.06), and the tested idea's size has t 1.10.
- **F4:** In the agitated regime on market-up days, lagging coins show only a weak reversal: the top-lag quintile earns +0.52 % (t 1.30, 277 cases), against +1.82 % on market-down days. The gap reverses mainly when the market itself fell.
- **F5:** Per case, the agitated, market-down, top-lag move (+1.82 %) is about 5 times the cost of one trade (0.34 %), while the tested idea's unusual move (+0.31 %) was 0.9 times that cost.
- **F6:** After the market's own largest one-day falls, coins rebound the next day (lowest scaled decile +1.45 %, t 1.62, 177 days; choppy trend, lowest quartile of down days +2.15 %, t 2.00, 88 days). Given how many angles were read, this does not stand out from chance.

## Ideas
- `133-01.c1.d1.b2.g1_agitated-market-down-lag-rebound` (from F1, F2, F3, F4, F5): In an agitated market, on a day the crypto market's average one-day move is down and a coin falls further than the market, the coin rises over the next day. The further it fell behind the market that day, relative to its usual gap from the market, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
