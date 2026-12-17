---
line: 7.g patterns
backtest: 133-03.b2.b1_calm-broken-low-more-coins_1d
idea tested: 133-03.b2.b1_calm-broken-low-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4529 USD
---
## Findings
- **F1:** The tested book does not pay. Its Sharpe is -0.10 against a holding Sharpe about 0.70 higher, and it loses -4.0 % a year over 7.84 years. Per case the idea's total move is +0.40 %, only 1.2 times the 0.33 % a trade costs, and its unusual move of +1.17 % has a t of 1.33 over 280 days. On the explore half the book's bar gain in calm is indistinguishable from 0 in every trend: choppy +0.016 % (t 0.26, 906 bars), falling -0.014 % (t -0.31, 1424 bars), rising -0.020 % (t -0.80, 964 bars).
- **F2:** The forecast is not graded the way the idea says. On the 10-bar grid, the short-forecast cases fall against drift in the weakest tercile (-4.5 %, t -1.06, n 16) and the middle tercile (-8.7 %, t -2.60, n 15). The strongest tercile does not fall at all (+0.9 %, t 0.33, n 16).
- **F3:** Rebuilt from the bars, breaks of a 90-day swing low do not fall more the more often the low held. The 10-day move against drift is -1.2 % after 1 touch (t -0.78, 114 cases), -1.0 % after 2 (t -0.35, 36), -4.6 % after 3 (t -1.51, 15) and -2.7 % after 4 or more (t -0.93, 8). None of these is distinguishable from 0.
- **F4:** Calm bars carry a general fall that the idea does not explain. On the 10-bar grid, calm falling bars end -2.6 % against drift (t -2.19, 139 cases; t -1.48 with cases of one day summed, 67 days) and calm choppy bars -2.2 % (t -1.68, 89). Agitated bars end higher in every trend: choppy +3.6 %, falling +3.0 %, rising +1.2 %.
- **F5:** In calm bars, the further the close sits below its 90-day high, the lower its next 10 days: Spearman rho 0.245 (p 0.002), against -0.02 (p 0.79) in agitated bars. The band 25 to 40 % below the high ends -9.7 % against drift (t -3.12, 33 cases, 19 days), and closes within 5 % of the high end +0.9 % (t 0.24). This repeats ideas the map already holds: 035-01.b1 "calm market nearness to high" on both sides, and 070-01.b1.b1 "calm decline depth fade".
- **F6:** The brief's mirror situation in calm, a close breaking above a past swing high, fails rather than runs on. It ends -4.1 % after 1 touch (t -1.33, 51 cases) and -5.6 % after 2 (t -3.07, 26 cases). It is not graded by the touch count: -3.1 % after 3 (t -0.76, 9) and +32.5 % after 4 or more (t 1.43, 5). One cell of about 30 reaching |t| 3 is within what chance gives over this many angles.
- **F7:** By weekday, only Saturday's next-day move stands apart from drift: +0.40 % (t 2.42, 1031 days). The other six days range from -0.38 % to +0.29 % (|t| ≤ 1.75). One of seven weekdays at t 2.4 is within chance.

## Ideas
- No ideas: The one pattern that stands out (F5) is the calm-market distance-to-high fade the map already holds (035-01.b1, 070-01.b1.b1). The on-theme patterns are either not graded (F2, F3, F6), as an idea must be, or not distinguishable from chance across the roughly 60 groupings looked at: forecast terciles, trend by agitation, distance to the 90-day low and high, last-day move, 20-day return, weekday, and touch counts of low and high breaks by agitation (F6, F7).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
