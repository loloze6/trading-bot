---
line: 7.g patterns
backtest: 033-01.d2.b2_outsized-fall-three-day-rebound_1d
idea tested: 033-01.d2.b2_outsized-fall-three-day-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4008 USD
---
## Findings
- **F1:** Inside the explore half, falling agitated holds only 395 coin-bars, giving 130 non-overlapping 3-day grid cases and 43 on down days. Across all 130 grid cases the 3-day return in excess of the coin's drift averages +0.88 % with t 1.43, which cannot be told from 0.
- **F2:** On the 43 down-day grid cases, the 3-day excess return by quartile of the scaled fall is -0.02 %, +0.78 %, -0.43 % and +4.78 % (top quartile t 1.20). The slope's t is 1.06, so a graded rebound is not established on this half, in line with step 5's slope t of 1.11.
- **F3:** No other bar feature grades the 3-day move in falling agitated. The 3-day slope t-statistics are:
- **F4:** The 3-day excess return by weekday ranges from -3.70 % (Thursday) to +5.12 % (Wednesday) on 17 to 20 cases each, with no pattern. The 1-day version ranges from -1.50 % to +1.65 % on 53 to 58 cases each.
- **F5:** Trades by entry-forecast quartile net +1.30 %, +1.79 %, +2.19 % and +3.09 % on about 52 trades each. The rise is monotone, but these are summed trade returns, not the book's daily returns, and it is the tested idea's own grading rather than a new pattern.
- **F6:** Trades by duration quartile earn +3.44 % (mean 1.0 day), +3.04 % (2.7 days), +2.58 % (4.1 days) and -0.72 % (11.5 days). Duration is set by the forecast's own exit, so the long trades are the coin's continued slides rather than a separate pattern on the bars.
- **F7:** The few extreme bins sit alone inside non-monotone sequences, among about 30 tables of 3 to 5 bins each, so they read as chance:

## Ideas
- No ideas: In falling agitated, long, on the explore half (130 grid cases, 43 on down days), none of the features I tested stands out from chance across about 30 tables. That covered the scaled fall, 1-, 5- and 20-day returns, close location, range, distance from recent highs and lows, run length, volume, volatility ratio, weekday, window, coin, entry forecast and trade duration; the only monotone gradings (F5, F6) are the tested idea's own forecast and its exit.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
