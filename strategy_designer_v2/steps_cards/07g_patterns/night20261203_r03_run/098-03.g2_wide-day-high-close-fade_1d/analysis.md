---
line: 7.g patterns
backtest: 098-03.g2_wide-day-high-close-fade_1d
idea tested: 098-03.g2_wide-day-high-close-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3965 USD
---
## Findings
- **F1:** In rising calm bars, the forward 2-day return minus holding falls as the close nears the day's high, but only on the even 2-day grid (slope -0.038, t -2.85, 458 cases); on the grid shifted by one day it reverses (slope +0.014, t +1.09, 457 cases). At 3 days the three shifts give t -2.24, +2.11 and -3.29. The near-high gradient depends on where the grid starts, so it is not a stable effect.
- **F2:** On the even grid, the nearest-to-high fifth of rising calm days is followed by -1.09 % against holding over 2 days and the farthest by +1.32 % (Spearman 0.166, p 0.0003, 458 cases). The top-quarter-of-range cases alone are only -0.80 % (t -1.53, 146 cases), while low closes rebound +1.96 % (t 1.80, 58 cases). The gradient comes mostly from the low end, as the brief warned.
- **F3:** The even-grid near-high slope sits entirely in windows w13-18 (t -2.95, 299 cases), with none in w1-12 (t -0.39, 97 cases). By year, near-high-half cases range from -1.59 % (2019) to +0.25 % (2020), and by coin from -2.02 % (ZEC, 16 cases) to +0.04 % (BTC, 111 cases), so no window, year or coin carries a consistent give-back.
- **F4:** Among rising calm up days on the even grid, the size of the scaled rise does not grade the 2-day excess return (slope t -1.23, 221 cases), and neither does near-high times the scaled rise (t -1.64). The scaled day range does not grade it either (Spearman 0.058, p 0.25), nor the 5-, 10- or 20-day scaled return (p 0.57 to 0.72). A larger upper wick is followed by higher, not lower, 2-day returns (Spearman 0.118, p 0.012).
- **F5:** Across 10 features at two horizons, weekday, year and coin, the only other pattern at |t| above 2 is Sunday's 2-day excess of -1.66 % (t -2.30, 64 cases). One weekday in seven at that level is within chance.
- **F6:** The tested book's unusual move is -0.15 % per case (t -0.51, 445 days) and its strength -0.007, against a trade cost of 0.30 %. Shorting gives up a normal drift of 0.28 % per case in a rising market, for a total of -0.43 %. Even F2's best cell, -0.80 % against holding, would be eaten by the cost and the drift.

## Ideas
- No ideas: In rising calm markets, the only give-back after near-high closes flips sign with the grid's start (F1), lives in one stretch of windows (F3), comes mostly from low-close rebounds rather than strong-close fades (F2), and no other feature, weekday, year or coin stands out after this many looks (F4, F5). The brief's short-side effect is not in these data, and no short pattern here is large enough to pay a 0.30 % trade against the uptrend's drift (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
