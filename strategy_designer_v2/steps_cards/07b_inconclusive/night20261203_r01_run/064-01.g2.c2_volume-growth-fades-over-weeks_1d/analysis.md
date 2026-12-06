---
line: 7.b inconclusive
backtest: 064-01.g2.c2_volume-growth-fades-over-weeks_1d
idea tested: 064-01.g2.c2_volume-growth-fades-over-weeks
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3998 USD
---
## Findings
- **F1:** Step 5's measure points the way the idea predicts but stops short of the bar: the slope is +0.0030 with t 1.70 on 180 independent 20-day cases. On the explore half alone, the same slope is +0.0056 with t 1.53 on 62 cases. The idea's size is close to nothing: an unusual move of +0.31 % per case, t 0.12 over 147 days, a strength of -0.012 of a usual 20-day move of 23.73 %.
- **F2:** The effect grows with the horizon. On the explore half, the forecast's slope has t 0.82 at 5 days, 0.77 at 10 days, 1.53 at 20 days and 2.10 at 40 days, on 274, 135, 62 and 29 cases. The short side (volume grew, forecast below 0) earns little at 20 days: mean move against drift -6.8 %, t -0.97, 23 cases. At 40 days it earns -30.5 %, t -3.37, 11 cases, a raw return of -20.1 %.
- **F3:** Measured on the raw 30-day log volume change instead of the forecast, which is standardised over its own past 60 values, the relation is clearer and in the idea's direction. More growth is followed by a lower return against drift, with slopes of t -2.85 at 5 days (121 cases), -3.19 at 10 days (58 cases) and -2.46 at 20 days (26 cases). In the top quintile of volume growth (log ratio +0.73), the next 20 days return -7.1 % against drift and -0.5 % raw. In the bottom quintile (-0.67), they return +31.1 % and +37.1 %. The forecast and the raw change correlate at -0.87.
- **F4:** The effect is mixed across coins and years at 20 days. By coin, BTC has a slope of t -2.08 on 30 cases, against the idea, while XRP has t +2.78 on 6 cases and ETH t +1.42 on 10, both with it. By year, 2021 has t +2.47 on 27 cases and 2019 has t -2.32 on 5. The pooled t is held down by BTC, which is half of the explore cases, and by too few cases on the other coins.
- **F5:** The test used 12 coins, and only 6 of them ran in the explore half's windows of the regime. The data holds coins never tested here in the same regime: LTC in all four folds, and SOL, AVAX, LINK, UNI, AAVE, NEAR, SUI, TAO and ONDO in folds A and D. With these coins, the 180 cases that left t at 1.70 could become more.

## Ideas
- `064-01.g2.c2.b1_volume-growth-fades-more-coins` (from F1, F4, F5): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the lower its return over the next 20 days.
- `064-01.g2.c2.b2_volume-growth-fades-over-40-days` (from F2, F3): In a rising, agitated market, the more a coin's total volume over the last 30 days has grown against the 30 days before, the lower its return over the next 40 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
