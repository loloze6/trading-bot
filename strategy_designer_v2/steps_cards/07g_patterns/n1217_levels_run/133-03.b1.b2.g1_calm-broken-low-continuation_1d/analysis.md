---
line: 7.g patterns
backtest: 133-03.b1.b2.g1_calm-broken-low-continuation_1d
idea tested: 133-03.b1.b2.g1_calm-broken-low-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4371 USD
---
## Findings
- **F1:** In calm markets, a coin whose close sat below a swing low it had bounced from in the past 90 days went on to underperform its normal 10-day drift in every trend. The excess returns were -5.56 % in rising calm (t -2.66, 27 grid cases), -4.32 % in falling calm (t -3.23, 93 cases) and -3.18 % in choppy calm (t -1.66, 28 cases). Calm grid bars with no broken low showed no such fall: +2.80 % in rising (t 0.94), +0.97 % in falling (t 0.44) and -1.79 % in choppy (t -1.04). These t's are per case and not clustered by day, and the cases sit on every bar of the 10-bar grid, not only fresh breaks.
- **F2:** In calm markets the further fall grows with how far the close sits under the broken low. By depth quartile, the 10-day excess returns are -2.40 % (t -1.22, 42 cases), -4.18 % (t -2.65, 44), -5.13 % (t -2.93, 38) and -6.74 % (t -2.18, 24), which is monotone. In agitated markets the same quartiles give +0.49 %, +6.04 %, -2.50 % and +3.82 %, with no order.
- **F3:** The number of times the level had held does not grade the calm fall, which goes against the brief's claim. By touch count the excess returns are -3.61 % for 1 touch (t -2.74, 62 cases), -4.77 % for 2 (t -2.82, 29), -9.72 % for 3 (t -3.93, 11) and -3.74 % for 4 or more (t -1.60, 46). Levels with the most touches fall least among those with two or more touches. The tested forecast multiplies depth by touches, which mixes the part that grades with the part that does not. This may be one reason its per-signal unusual move (+0.94 %, t 1.38) is far below the grid's roughly -4 % on calm broken bars.
- **F4:** Broken lows in agitated markets did not continue lower; they leaned towards snapping back. Falling agitated gave +5.20 % (t 1.89, 36 cases) and rising agitated -0.38 % (t -0.16, 61 cases). This is consistent with the calm-only confinement, and the falling-agitated rebound is already held on the regime map (7 long strategies).
- **F5:** The book's own position gain on calm days was positive only in falling calm: +12.6 bps a day (t 1.38, 1069 position-days). It was -12.5 bps in rising calm (t -0.75, 334) and -4.7 bps in choppy calm (t -0.27, 347). The book's Sharpe was -0.11, and the per-signal total move of +0.26 % was 0.8 times the 0.33 % cost of a trade.
- **F6:** The other bar patterns I looked at do not stand out given how many angles I read (about 40 groupings). In calm markets the day after a 1-to-2-sigma down day rose +0.80 % (t 2.53, 256 days). Thursdays and Fridays were followed by +0.69 % and +0.63 % (t 3.6 and 3.5), but these are raw returns against a positive overall drift. Neither is a finding I would build on.

## Ideas
- `133-03.b1.b2.g1.g1_calm-broken-low-depth-continuation` (from F1, F2, F3): In a calm market, when a coin closes below a swing low it bounced from in the past 90 days, it keeps falling over the next 10 days, and the deeper its close sits under that low, the larger the further fall.
- `133-03.b1.b2.g1.g2_rising-calm-broken-low-fall` (from F1, F2, F5): In a rising, calm market, when a coin closes below a swing low it bounced from in the past 90 days, it falls over the next 10 days, and the deeper its close sits under that low, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
