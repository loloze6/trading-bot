---
line: 7.b inconclusive
backtest: 133-03.g1.b1_crowd-selloff-rebounds-agitated_1d
idea tested: 133-03.g1.b1_crowd-selloff-rebounds-agitated
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 1.2163 USD
---
## Findings
- **F1:** The rebound the idea predicts is there and on its side: step 5 reads a mean unusual 2-day move of +1.42 % (day-pooled t 2.33, 239 days, 363 cases). On the explore half, 61 cases give +5.6 % (t 3.0) over 2 days and +3.8 % (t 2.6) over 1 day. The rebound fades by 5 days (t 1.76, median -0.4 %).
- **F2:** The test is inconclusive only because the grading fails. Step 5's slope of the unusual move on forecast size is -0.00106. On the explore half the slope t on the forecast is -0.35 (Spearman +0.03), and it is negative for every factor: the fall -0.83, the count jump -0.35, the size drop -0.10, their product -0.28. The highest third of the product earns +1.1 % (t 0.4) against +6.5 % (t 2.9) for the lowest third.
- **F3:** The forecast is pinned at its cap of 20 in 49 % of cases (its upper quartile edge is 20.0), so half the cases carry no grade at all.
- **F4:** The rebound is uneven over time and depends on a few large moves. It is +8.5 % (t 2.7, 34 cases) in 2021, against +1.8 % (t 1.2, 21 cases) in 2020 and +2.1 % (t 1.2, 6 cases) in 2019. Windows w16 and w17 carry most of it. The top 5 % of cases make 43 % of the summed move.
- **F5:** The rebound does not depend on the trend inside the agitated regime: falling +3.8 % (t 2.9, 16 cases), rising +6.8 % (t 2.1, 32 cases), choppy +4.9 % (t 1.6, 13 cases). Only three coins carry it (ZEC t 2.2, XRP t 1.9, BCH t 1.5), because the other brief coins had no data in these windows.

## Ideas
- `133-03.g1.b1.b1_crowd-selloff-rebound-more-coins` (from F1, F2, F3, F5): A coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is followed by a rise over the next 2 days, only while the coin is in an agitated market. The bigger the fall in usual moves, the count jump and the size drop together, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
