---
line: 7.g patterns
backtest: 107-02_deep-thin-fall-rebound_1d
idea tested: 107-02_deep-thin-fall-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3796 USD
---
## Findings
- **F1:** Across the 86 non-overlapping 5-day cases in choppy calm on the explore windows, the coin's 5-day return minus its normal drift averaged -1.80 % (t -1.63), and the 438 choppy-calm coin-days averaged -0.41 % a day against the drift (t -1.83). This regime had no rebound tilt for a long-only idea to sit on.
- **F2:** The brief's comparison does not appear. Among choppy-calm 3-day falls, falls on light volume (3-day volume under the prior 20-day mean) did no better than falls on heavy volume: next 1 day +0.19 % against -0.28 % (93 vs 61 cases, Welch t 0.49), next 3 days +0.81 % against -0.10 % (28 vs 19 cases, Welch t 0.22).
- **F3:** The rebound does not grow with how deep and thin the fall is. The slope of the excess return on the fall-over-volume reading had t 0.15 over the next day (154 falls) and t 0.44 over the next 3 days (47 falls). Over 3 days the thinnest third (volume ratio 0.75) did worst, -0.88 %, against +1.77 % for the least thin third.
- **F4:** Volume read alone carries no forecast either. On the 5-day grid, the quintiles of the 3-day volume ratio ran from -3.5 % to +2.2 % with no order (slope t -0.58), and the quintiles of the 1-day volume ratio gave slope t 0.21.
- **F5:** The book lost because it was long on the wrong days. On choppy-calm bars where it held a position, the coin's next-day return was -17.9 bps; on bars where it was flat it was -3.4 bps. The mean gain was -7.5 bps a bar, at a mean allocation of 0.33.
- **F6:** No other angle stands out after this many looks (11 bar features by quintile, weekday, window).

## Ideas
- No ideas: In choppy calm, neither the light-volume fall nor any other bar feature I examined (returns over 1 to 20 days, volume ratios, close location, range width, distance from the 20-day high and low, volatility level, weekday, window) gives a long-side effect that stands out from chance on 86 independent 5-day cases. The brief's effect is not in this data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
