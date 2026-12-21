---
line: 7.g patterns
backtest: 133-03.c1_broad-rise-fades-in-chop_1d
idea tested: 133-03.c1_broad-rise-fades-in-chop
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4346 USD
---
## Findings
- **F1:** In a calm market, a coin's 3-day fall made together with most of the other coins kept falling over the next 5 days. The unusual move in the fall's direction was +3.46 % (t 2.68, 139 cases on 63 days), against -1.38 % (t -0.69) for calm falls made against the market and +0.33 % (t 0.16) for calm falls made while the market was split.
- **F2:** In calm falls, the continuation grows with the share of other coins that fell too. It is +0.16 % (t 0.10, 44 cases) when the coin fell against the market, +1.71 % (20 cases) at net agreement 0 to 0.5, +2.70 % (10 cases) at 0.5 to 0.8, and +3.43 % (t 2.23, 116 cases on 55 days) at 0.8 to 1.
- **F3:** The calm broad-fall continuation is the same sign in both halves of the data: +4.51 % (t 1.49, 45 cases) in w1-9 and +2.95 % (t 2.32, 94 cases) in w10-18. It is positive on all five coins that carry cases (LTC +3.69 % t 2.34, XMR +3.97 % t 2.37, DOGE +7.91 %, TRX +2.07 %, BCH +1.41 %). It is also positive in all three trends: falling +4.07 % (t 2.19), rising +3.73 % (t 1.80) and choppy +1.88 % (t 0.99).
- **F4:** Read without the coin's own direction, calm days with broad 3-day falls among the other coins were followed by a coin's 5-day unusual move of -2.83 % (t -2.13, 140 cases on 70 days). After broad falls in agitated markets the move was -0.29 % (t -0.17).
- **F5:** The tested situation, a choppy-market rise made with most coins, gave back -3.37 % over 5 days (t -1.71, 101 cases on 47 days), and -1.15 % over 3 days (t -1.26). The verdict on the book's own cases was -0.02 % (t -0.04, 845 cases). The fade is not separable from chance.
- **F6:** Across all regimes, the coin's continuation after its 3-day move did not depend on how many coins moved with it. The slope of continuation on agreement was t -0.99 in choppy, 0.94 in falling and 0.89 in rising markets. No cell of rises made with the market reached |t| 2.
- **F7:** The book lost money on Saturdays: -12.5 bps a day (t -2.68, 910 coin-days), against -12.5 to +7.5 bps on the other weekdays. This is one of seven weekday cells and is not taken as a finding to act on.
- **F8:** The continuation after a calm broad fall, about +3.4 % per 5-day case, is about ten times the 0.33 % cost of one trade.

## Ideas
- `133-03.c1.g1_calm-broad-fall-continues` (from F1, F2, F3, F4, F8): In a calm market, a coin that has fallen over the last 3 days together with most of the run's other coins keeps falling over the next 5 days, and the further fall is larger the larger the share of other coins that fell over those 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
