---
line: 7.b inconclusive
backtest: 133-01.c1.d1_rising-market-lag-rebounds-next-day_1d
idea tested: 133-01.c1.d1_rising-market-lag-rebounds-next-day
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.7534 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar: the forecast-weighted next-day excess return is +0.258 % with a day-clustered t of 1.51, over 4494 bars on 1962 days, with a Spearman of +0.037. The size is +0.09 % per case (t 0.58, 1500 days), 0.023 of the coin's usual 5.40 % daily move.
- **F2:** In the rising market the rebound is concentrated on days the market itself fell, and both groups are far apart. When the coin lagged on a market-down day, the next day's excess return is +113 bps (n 613, 330 days, t 1.44 equal-weighted; +109 bps with t 2.35 forecast-weighted). When the coin lagged on a market-up day, it is -16 bps (n 860, 450 days, t -0.56).
- **F3:** The rebound grows with the size of the lag, but the largest lags are few. In the rising market, lags of 1 to 2 usual gaps return +66 to +67 bps (n 361). Lags above 3 usual gaps return +414 bps (n 26, t 2.42). On market-down days, lags above 2 usual gaps return +249 bps (n 30, 26 days, t 2.60).
- **F4:** The effect is broad across the record but thin on each coin, so too few cases rather than a single source keeps it unclear. In the rising market, 7 of 9 coins show a positive next-day mean after a lag (BCH +54 bps, ZEC +38, TRX +83, LTC +11, ADA +10), and none has a t above 1.2. By year, the means are positive in 2017, 2019 and 2021 and negative in 2016, 2018 and 2020, all with |t| < 1.7.
- **F5:** The lag does not rebound outside the rising market, which supports keeping the idea's regime. After a lag, the next day's excess return is -17 bps in falling markets (n 1272, t -1.27) and +8 bps in choppy markets (n 996, t 0.38), against +37 bps in rising markets (n 1473, t 1.19).

## Ideas
- `133-01.c1.d1.b1_market-lag-rebound-more-coins` (from F1, F3, F4): In a rising market, when a coin's one-day return falls short of the crypto market's average one-day move, the coin rises over the next day, and the further it fell behind the market that day, relative to its usual gap, the larger the rise.
- `133-01.c1.d1.b2_lag-on-market-down-days` (from F2, F3, F5): In a rising market, on a day the crypto market's average one-day move is down and a coin's one-day return falls further than the market's, the coin rises over the next day. The further it fell behind the market that day, relative to its usual gap, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
