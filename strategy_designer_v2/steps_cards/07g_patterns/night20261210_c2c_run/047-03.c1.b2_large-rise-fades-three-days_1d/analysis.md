---
line: 7.g patterns
backtest: 047-03.c1.b2_large-rise-fades-three-days_1d
idea tested: 047-03.c1.b2_large-rise-fades-three-days
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3713 USD
---
## Findings
- **F1:** In the falling agitated regime, on the explore half, coins rose rather than fell over the next 3 days: the mean unusual 3-day move on the non-overlapping grid was +1.29 % (t 2.30, 120 cases), and +0.43 % over the next day on all 364 regime days. A short book there runs against the coin's own move.
- **F2:** The tested fade of up days is absent. After up days on the 3-day grid, the unusual move was positive in every size tercile: +2.94 % (t 2.49, 22 cases) for the smallest rises, +1.16 % (t 0.88, 22) for the middle and +2.33 % (t 1.80, 23) for the largest. The Spearman correlation of the 3-day move with the day's scaled return was +0.063 (p 0.50, 116 cases).
- **F3:** The book lost because its short positions met rising coins. On the 293 regime days it held a short, the next-day unusual move was +0.52 %, against +0.03 % on its 70 flat days.
- **F4:** No feature of the bar, the recent path or the regime's age points down in the regime.
- **F5:** The one graded reversal is on the long side. Next-day unusual moves after the largest scaled falls were +1.54 % (t 2.99, 71 days), against -0.03 % to +0.50 % in the other quintiles. This is the brief's down-day half, off this research's short side, and the map already holds five long strategies in falling agitated rebounds.

## Ideas
- No ideas: In falling agitated markets the coins drifted up after every situation measured (F1, F2, F3), and no short-side pattern stood out from chance across the roughly 20 angles explored (F4); the only graded reversal is a long rebound that is off this research's side and already held (F5).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
