---
line: 7.g patterns
backtest: 133-03.b2_calm-broken-low-runs-down_1d
idea tested: 133-03.b2_calm-broken-low-runs-down
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4183 USD
---
## Findings
- **F1:** In calm markets, a coin's position in its own 90-day range, read at the close, grades the next 10 days' excess return. The correlation with the drift-removed, volatility-scaled 10-day move is r 0.264 (t 4.15, 233 non-overlapping cases). It holds in both halves of the explore windows (w1-11: r 0.305, t 3.36; w12-18: r 0.196, t 2.18). Distance under the 90-day high gives the same result (r 0.263, t 4.14).
- **F2:** The calm cases in the lowest third of their 90-day range fall 5.7 % more than the coin's normal 10-day drift (t -2.92, 78 cases on 37 days). The highest third gains 2.3 % more (t 0.87, 78 cases on 50 days). The low-third fall is concentrated in falling calm markets: -6.1 %, t -2.63, 63 cases on 26 days.
- **F3:** The same range-position grading is absent in agitated markets (r -0.023, t -0.33, 200 cases). Across all non-overlapping 10-day cells, falling calm cells fell 2.6 % below drift (t -2.19, 139 cells), while falling agitated cells rose 3.0 % above it (t 1.37, 53 cells).
- **F4:** The range effect is not spread evenly across coins. It is strong on ETH (r 0.455, t 3.82, 58 cases) and XRP (r 0.382, t 2.58, 41 cases), and absent on LTC (r -0.025, t -0.21, 70 cases).
- **F5:** The tested idea's own grading adds little.
- **F6:** Other angles showed nothing that stands out after this many looks.

## Ideas
- No ideas: The one pattern that stands out (F1, F2: in calm markets, closes low in the 90-day range keep falling, graded by range position) repeats strategies the regime map already holds. These are 035-01.b1 "calm market nearness to high", which bets both sides, and the falling calm short fades (070-01.b1.b1 "calm decline depth fade", 070-01.b1.b1.b1). The tested idea's test-count grading itself shows no separate effect (F5). Every other angle I looked at (trend × agitation cells, forecast bins, 20-day and 5-day returns, volatility level and volatility ratio, distance to the 90-day low, day range, close location, weekday, book returns by regime and by coin) gave nothing stable across window halves (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
