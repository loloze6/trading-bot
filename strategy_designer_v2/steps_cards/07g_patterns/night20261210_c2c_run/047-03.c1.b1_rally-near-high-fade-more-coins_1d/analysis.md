---
line: 7.g patterns
backtest: 047-03.c1.b1_rally-near-high-fade-more-coins_1d
idea tested: 047-03.c1.b1_rally-near-high-fade-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3799 USD
---
## Findings
- **F1:** In falling agitated markets the coins rose more than their normal drift, which works against any short. The next-day excess return was +0.43 % (t 1.41, 363 coin-days). The next-five-day excess return was +2.14 % (t 3.16, 356 coin-days, day-clustered, overlapping).
- **F2:** The book's short positions lost on every coin. The mean gain per bar in a position was -23.8 bps, and by coin it ranged from -18.1 bps on BTC (141 bars) to -32.8 bps on XMR (59 bars).
- **F3:** The tested gradient runs the wrong way for a short. On up days the 3-day excess return was +3.30 % in the tercile furthest from the 30-day high (mean distance -27 %, t 1.98, 21 cases) and +2.28 % in the tercile nearest the high (mean distance -1 %, t 1.78, 21 cases). No tercile was followed by a fall.
- **F4:** The largest next-day move was after the biggest volatility-scaled falls, and it went up. The lowest quintile of the day's move over its 20-day volatility (mean z -1.00) was followed by +1.54 % excess the next day (t 2.99, 71 cases). The highest quintile (mean z +1.43) was followed by +0.50 % (t 1.18, 71 cases), a further rise rather than the fall the brief expects.
- **F5:** None of the 11 groupings I measured for a short-side signal gave a bucket with a negative excess return and |t| above 1.1. They covered the size of the up day, its close location and upper wick, the run of up days, relative volume, the 3-day, 7-day and 30-day context, range, 20-day volatility, weekday and window. The most negative buckets were -1.34 % over 3 days in the fourth 20-day-volatility quintile (t -1.02, 23 cases) and -0.60 % the next day on up days that closed lowest in their range (t -0.96, 52 cases).
- **F6:** The total move per case was -0.65 % in the short's direction against a cost of 0.31 % per trade, so the book paid costs on a move that went against it. The unusual move was -0.30 % (t -0.63, 321 days).

## Ideas
- No ideas: Across 11 groupings and two horizons, falling agitated markets showed only the long-side rebound the regime map already holds (5 falling agitated long specialists), and no situation was followed by a fall that stands out from chance, so no short idea on the brief's theme is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
