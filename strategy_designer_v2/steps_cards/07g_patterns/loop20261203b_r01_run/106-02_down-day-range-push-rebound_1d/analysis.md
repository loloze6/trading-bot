---
line: 7.g patterns
backtest: 106-02_down-day-range-push-rebound_1d
idea tested: 106-02_down-day-range-push-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4139 USD
---
## Findings
- **F1:** The tested idea's grading is not in the bars. On the 258 non-overlapping 3-day cases in choppy agitated markets, the day's return graded nothing: the largest-fall fifth (ret1 ≤ −3.4 %) earned +1.39 % excess over 3 days and the largest-rise fifth earned +0.75 % (top minus bottom −0.64 %, t −0.23). Among down days only, the lowest quarter of the 20-day range earned +1.67 % and the highest quarter −0.28 % (difference −1.95 %, t −0.67). This matches step 5's failed median split (−0.92 %).
- **F2:** The close's place inside the day's own high-low range carries a next-day effect in choppy agitated markets. On down days, the lowest-close quarter was followed by +1.39 % (t 2.34, n 90) and the highest by +0.67 % (t 0.86, n 90). On up days, the lowest-close quarter was followed by +0.95 % (t 1.05, n 101) and the highest-close quarter by −1.48 % (t −2.78, n 101).
- **F3:** The 3-day version of the low-close rebound does not survive a change of grid. Down days in the lowest close quarter earned +4.76 % (t 2.87, n 27) on grid offset 0, +2.31 % (t 1.47, n 36) on offset 1 and +0.60 % (t 0.65, n 26) on offset 2.
- **F4:** Wide down days (the top quarter of the day's width against its 20-day mean) earned +3.81 %, +4.33 % and +2.76 % excess over 3 days on the three grid offsets (t 2.49, 1.71, 1.02; n 24 to 33). Narrow down days earned −2.24 %, +0.62 % and +0.49 %. This is a wide, low-closing down day, the setup the map already holds in choppy agitated long (076-02.b1, 077-01, 077-01.b1, 077-03.d1).
- **F5:** Weekday effects change sign with the grid, so they are chance. Monday was +4.61 % (t 3.04) on offset 0 and −0.66 % (t −0.33) on offset 2. Saturday was +3.00 % (t 2.39) on offset 0 and −2.43 % (t −2.00) on offset 1. Friday was −2.35 % (t −2.14) on offset 0 and +2.80 % (t 2.15) on offset 2.
- **F6:** In choppy agitated markets, 5-day and 10-day returns, position in the 20-day range, 20-day volatility and relative volume grade nothing over 3 days. All their top-minus-bottom fifths have |t| < 0.8.

## Ideas
- No ideas: The only patterns that hold up across grids are the low-close and wide-down-day rebounds (F2, F4), which the regime map already holds in choppy agitated long. The tested fall-through-range grading (F1), the 3-day low-close effect (F3), the weekday effects (F5) and the other gradings (F6) cannot be told apart from chance across the many angles looked at.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
