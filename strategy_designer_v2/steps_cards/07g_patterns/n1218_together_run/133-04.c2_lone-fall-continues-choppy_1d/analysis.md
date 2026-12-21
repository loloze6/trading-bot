---
line: 7.g patterns
backtest: 133-04.c2_lone-fall-continues-choppy_1d
idea tested: 133-04.c2_lone-fall-continues-choppy
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4315 USD
---
## Findings
- **F1:** In the choppy regime, a coin's next 3 days run against the other coins' median 3-day move. Regressed day by day, the slope is -0.22 (t -2.65, 129 days, Spearman -0.18, p 0.001). The falling regime shows no such link (slope -0.03, t -0.25, 117 days), and neither does the rising one (slope +0.03, t 0.22, 170 days).
- **F2:** In the same choppy regime the reversal is sharper over the next single day: slope -0.29, t -4.78 on 129 days. This is the one result that stands well clear of the many angles looked at.
- **F3:** Inside choppy, the reversal lives in the agitated state: slope -0.32, t -3.22, Spearman -0.42 (p 0.00001), 66 days. In the calm state the sign is reversed and weak (slope +0.20, t 1.49, 65 days).
- **F4:** In choppy, the reversal is carried by the market's part of the coin's move, not the coin's own part. In a two-part fit the market slope is -0.195 and the slope on the coin's excess over the market is -0.03. The share of other coins rising gives the same sign (slope -0.039, t -2.41).
- **F5:** In choppy, market rises are given back more than market falls are. The top quintile of the others' median 3-day move (mean +3.1 %) is followed by a 3-day excess move of -3.07 % (t -3.31, 66 cases), and the next quintile (+9.6 %) by -1.79 % (t -1.53). The bottom quintile (-11.0 %) is followed by only +1.22 % (t 1.03).
- **F6:** The choppy reversal holds across subsamples:
- **F7:** The tested lone-fall short lost money on the days it held a position: mean -0.10 % per active coin-day, 37 % of 375 active days positive, correlation -0.76 with the coin's return. Across all regimes, lone moves (others mostly moving the other way) did not continue: lone rises gave back -1.9 % (t -2.21, 122 cases) and lone falls -1.9 % (t -0.64, 119 cases).

## Ideas
- `133-04.c2.g1_choppy-agitated-broad-move-fades` (from F1, F3, F4, F6): In a choppy, agitated market, a coin moves against the other coins' recent common move over the next 3 days: it falls after the other coins' median 3-day return has risen and rises after it has fallen, more the larger that common move.
- `133-04.c2.g2_choppy-broad-rally-next-day-giveback` (from F2, F5, F4): In a choppy market, after the other coins' median 3-day return has risen, the coin falls over the next day, more the larger that rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
