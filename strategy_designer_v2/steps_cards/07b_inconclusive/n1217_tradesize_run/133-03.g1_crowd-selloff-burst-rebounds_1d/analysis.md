---
line: 7.b inconclusive
backtest: 133-03.g1_crowd-selloff-burst-rebounds_1d
idea tested: 133-03.g1_crowd-selloff-burst-rebounds
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3524 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but fails on its grading. Step 5's mean unusual 2-day return was +0.93 % (t 3.16, 1,685 cases on 924 days), yet the slope on the forecast was -0.033 and failed. On the explore half the same pattern holds: +1.22 % (t 1.76, 441 cases on 305 days), with a Spearman of -0.03 between forecast and unusual return.
- **F2:** The effect lives in agitated markets and is absent in calm ones. On cases with the agitation agitated, the unusual 2-day return is +6.0 % (t 2.79, 73 cases). On calm cases it is -0.26 % (t -0.33, 134 cases). On unknown cases it is +0.57 % (t 0.64, 234 cases).
- **F3:** The agitated edge holds under every trend, while calm cases are flat or negative.
- **F4:** The slope check fails partly because the forecast saturates, so mixing calm and agitated cases flattens the grading.
- **F5:** The effect is about the same size at every horizon, so the 2-day horizon is not misplaced. The mean unusual return over its standard deviation is 0.088 at 1 day, 0.106 at 2 days, 0.112 at 3 days, 0.103 at 5 days and 0.107 at 10 days, with t between 1.50 and 1.98.
- **F6:** The test already used every fold (A to D) on the brief's coins, so there is no more data to add. The explore-half years are mixed: 2021 gives +3.4 % (t 2.47, 180 cases) and 2018 gives -2.5 % (t -1.57, 72 cases).

## Ideas
- `133-03.g1.b1_crowd-selloff-rebounds-agitated` (from F1, F2, F3, F4): A coin's one-day fall made on a day when its number of trades jumps above its own 30-day norm while its average trade size falls below its norm is followed by a rise over the next 2 days, only while the coin is in an agitated market. The bigger the fall in usual moves, the count jump and the size drop together, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
