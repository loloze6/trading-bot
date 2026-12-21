---
line: 7.b inconclusive
backtest: 133-03.b2_small-trade-sell-off-rebounds_1d
idea tested: 133-03.b2_small-trade-sell-off-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3756 USD
---
## Findings
- **F1:** The test came out inconclusive because of how it was measured, not because the effect was missing. The forecast is capped at 20, and 52.4 % of the 441 explore-half cases sit at that cap, so the median forecast is 20 and the "upper half" (forecast strictly above the median) holds 0 cases. That left the supporting Welch t empty ("None, passed: False"), while the main measure met the confirm rule: +0.93 % unusual 2-day move, day-clustered t 3.16, 1685 cases on 924 days.
- **F2:** The effect lives in agitated markets. There, cases have a mean unusual move of +6.00 % (t 2.79, 73 cases on 61 days, strength 0.51). In calm markets it is -0.26 % (t -0.33, 134 cases), and on days with unknown agitation +0.57 % (t 0.64, 234 cases). Each of rising, choppy and falling agitated is positive: +9.19 % (t 2.19), +2.75 % (t 1.24) and +3.40 % (t 1.97).
- **F3:** The tested forecast does not grade the rebound. By terciles of the raw component the mean unusual move is +0.55 %, +2.34 % and +0.77 %, with Spearman rho -0.006 (441 cases). By forecast quartile the top quartile is +0.54 % against +2.10 % in the second.
- **F4:** The jump in trade count is the one part that grades. The mean unusual move rises from +0.57 % to +1.62 % to +2.43 % across terciles of trade count over its prior 30-day mean. Upper half minus lower half is +1.81 %, Welch t 1.65, 351 cases.
- **F5:** The depth of the fall does not grade. By terciles of the fall in usual moves the mean is +0.91 %, +2.82 % and +1.24 % (Welch upper minus lower -0.67 %, t -0.61). Inside agitated markets, small falls rebound +9.12 % and big falls +3.62 %.
- **F6:** The drop in average trade size grades the wrong way. Cases whose size ratio fell least (highest tercile) rebound +1.87 %, against +0.87 % for those whose size fell most.
- **F7:** The effect is uneven over time. 2021 carries it with +3.36 % (t 2.47, 180 cases), 2018 is -2.47 % (t -1.57, 72 cases), and 2019 and 2020 are near 0 (+0.11 %, +0.40 %).
- **F8:** The move is large enough to trade on. The total move per case is +1.16 %, 3.4 times the 0.34 % cost of a trade. The book's Sharpe of 0.59 fell short of holding's by 0.078, with a Calmar of 0.25, because the gain made in agitated periods is diluted by the flat calm periods.

## Ideas
- `133-03.b2.b1_agitated-crowd-sell-off-rebounds` (from F1, F2, F3, F4, F5, F6, F8): In an agitated market, a coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is partly given back over the next 2 days; the bigger the jump in trade count above its norm, the larger the rebound.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
