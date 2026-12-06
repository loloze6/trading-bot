---
line: 7.g patterns
backtest: 104-01_up-day-no-dip-rise_1d
idea tested: 104-01_up-day-no-dip-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3139 USD
---
## Findings
- **F1:** The tested idea's effect is not in these bars. On up days in choppy agitated markets, the open-to-low dip (in 20-day mean ranges) gives opposite results on different 3-day grids: on grid offset 0 the shallowest third averages +3.26 % excess against -0.67 % for the deepest third (t -1.52, 139 cases), and on offset 1 it is -2.83 % against +2.42 % (t +2.25, 109 cases). On offset 2 there is nothing (+1.50 % against +0.59 %, t -0.36, 140 cases). This matches step 5's t of -0.24 over 561 cases.
- **F2:** A low close is followed by a larger 3-day rise on every grid, but the effect is weak. The lowest close-location third beats the highest by +2.07 % (offset 0, t -1.52, 258 cases), +3.07 % (offset 1, t -1.70, 253) and +1.38 % (offset 2, t -0.75, 246). On up days at offset 1 the gap is +6.24 % (t -2.13, 114). This is the low-close rebound the map already holds in choppy agitated long (077-01, 077-03.d1), so it is not a discovery.
- **F3:** The weekday pattern is noise, because it changes with the grid. Monday has t 3.04 at offset 0 but -0.33 at offset 2. Friday has t -2.14 at offset 0 but +2.15 at offset 2. The book's active-day Wednesday mean of +0.95 % (t 3.41, 102 days) stands alone among 7 weekdays and has no reason behind it.
- **F4:** The regime's grid cases show a positive but uncertain excess return of +0.93 % per 3 days (t 1.31, 258 cases), with total move +1.85 %. The tested book's Sharpe of 0.90 sits below holding's (difference -0.19), so the book earns the coin's drift and nothing beyond it.
- **F5:** None of the other features separates the top third from the bottom third by |t| ≥ 1 at offset 0: day range, 1-, 5- and 10-day returns scaled by range, 20-day range position, volume ratio, upper wick, body and position size (all |t| ≤ 0.95).

## Ideas
- No ideas: Across the dip, the close location, wicks, range, recent returns, volume, the weekday, the grid offsets and the book's days, the only steady pattern is the low-close rebound (F2), which is weak and already held in choppy agitated long; everything else changes sign with the grid or stands alone among many angles (F1, F3, F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
