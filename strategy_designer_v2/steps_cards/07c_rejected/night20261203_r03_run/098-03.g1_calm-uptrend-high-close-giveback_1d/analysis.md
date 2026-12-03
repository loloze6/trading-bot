---
line: 7.c no effect
backtest: 098-03.g1_calm-uptrend-high-close-giveback_1d
idea tested: 098-03.g1_calm-uptrend-high-close-giveback
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6046 USD
---
## Findings
- **F1:** The tested gradient depends on which bars start the 2-day grid, so it is not a stable effect. In rising calm, the clustered-by-day slope of the 2-day excess return on close location has t -2.85 on the grid starting at bar 0 (458 cases, 268 days) and t +1.09 on the grid starting at bar 1 (457 cases, 267 days). At 3 days the three grids give t -1.66, +1.49 and -3.61.
- **F2:** What gradient there is comes mostly from rebounds at the low end, not from give-backs at the high end. On the bar-0 grid, closes in the bottom two fifths of the day's range are followed by +1.43 % (t 1.85, 86 cases) and +0.82 % (t 1.20) excess over 2 days. On the bar-1 grid, closes in the top fifth of the range (above 0.9) are followed by +0.26 % (t 0.27, 53 cases) and closes between 0.8 and 0.9 by +1.33 % (t 1.36, 60 cases).
- **F3:** Up days that close in the lower half of their range rebound strongly, +3.28 % excess over 2 days (t 2.19, 24 cases). Up days that close in the upper half are flat, -0.38 % (t -1.08, 213 cases). The long side, which this research excludes, carries the edge.
- **F4:** Across both grids, a close above 0.8 of the day's range gives back only when the coin is down over the past 5 days: -1.31 % excess over 2 days (t -2.41, 66 cases). When the past 5 days are up, it is followed by +0.54 % (t 1.16, 152 cases).
- **F5:** Among closes above 0.7 of the range, the give-back is graded by the past 5-day return scaled by the coin's daily swing. The deepest quartile of that return gives -1.26 % (t -2.44, 82 cases), the middle quartiles +0.22 % and -0.16 %, and the highest quartile +1.10 % (t 1.47).
- **F6:** The give-back after a pullback holds on both grids, at -1.66 % (t -2.17, 43 cases) and -0.72 % (t -1.30, 51 cases). It holds on BTC (-1.14 %, t -1.77, 39 cases) and ETH (-1.63 %, t -2.02, 36 cases), and in w11 (-2.74 %), w13 (-4.95 %) and w18 (-1.65 %, t -2.23). It does not hold in w14 (+0.14 %) or w15 (+1.41 %).
- **F7:** A large scaled rise alone does not predict a give-back:
- **F8:** Costs and drift work against the tested idea. Its unusual move per case is +0.02 % (t 0.08, 646 days), 0.1 times the 0.30 % cost of a trade. The coin's drift costs a short 0.28 % per 2 days in rising calm, and the book's Sharpe is -1.41.

## Ideas
- `098-03.g1.c1_strong-close-after-pullback-fades` (from F4, F5, F6, F2, F8): In a rising, calm market, a day that closes near its high after the coin has fallen over the previous five days gives back over the next two days. The give-back is larger the nearer the close sits to the high and the deeper the five-day fall against the coin's usual daily swing.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
