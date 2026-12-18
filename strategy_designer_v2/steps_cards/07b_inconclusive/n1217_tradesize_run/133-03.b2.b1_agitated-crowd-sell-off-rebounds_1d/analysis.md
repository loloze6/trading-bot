---
line: 7.b inconclusive
backtest: 133-03.b2.b1_agitated-crowd-sell-off-rebounds_1d
idea tested: 133-03.b2.b1_agitated-crowd-sell-off-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3367 USD
---
## Findings
- **F1:** The main measure points the predicted way but falls short of the bar: the mean unusual 2-day return after a bet opens is +1.64 % with t 1.70 (183 cases on 116 days), and the idea's size is +1.42 % per case with t 2.34 (363 cases, 239 days), 0.186 of a usual move and 4.2 times the 0.34 % cost of a trade.
- **F2:** The test ran on only 5 of its 12 coins (BCH, DOGE, TRX, XRP, ZEC), and DOGE and TRX ran in only 2 and 1 windows; in the explore half that left 61 signals. More coins with daily trade counts are available (BTC, ETH, LTC, XMR, ADA, LINK, UNI, AAVE, AVAX, SOL, INJ, NEAR), so the shortfall is too few cases.
- **F3:** In the explore half the rebound is positive everywhere it can be split, with no part where it is absent:
- **F4:** At 2 days the grading the supporting check needs does not show:

## Ideas
- `133-03.b2.b1.b1_crowd-sell-off-more-coins` (from F1, F2, F3): In an agitated market, a coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is partly given back over the next 2 days; the bigger the jump in trade count above its norm, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
