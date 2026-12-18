---
line: 7.c no effect
backtest: 133-02_medium-lag-keeps-falling_1d
idea tested: 133-02_medium-lag-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5508 USD
---
## Findings
- **F1:** The tested lag does not carry on over its own 14 days. With a 14-day gap and a 14-day horizon, the slope of the coin's move against the others' mean on the gap is -0.0014 (t -0.02, clustered by day, 413 cases on 63 days), and on the lagging side alone it is +0.0008 (t 0.01). The weakest fifth (gap -18.4 %) then ran +0.45 % ahead of the others (t 0.20, 43 days), and its unusual move was +3.35 % against the short.
- **F2:** The market rose under the short bet. The coin's normal 14-day drift was -2.01 % in the short's direction, and the total move per case was -1.54 % against a cost of 0.34 %. Every coin's mean move was upward, which the short paid for, so the book's Sharpe was -0.76.
- **F3:** Over 28 days the relative lead is given back. The slope of the coin's 28-day move against the others' mean on the gap is -0.279 (t -4.45) for a 7-day gap and -0.195 (t -3.75) for a 14-day gap, both clustered by day on 177 cases over 27 days. Only windows w10 to w18 carry the other coins, so this rests on few independent days.
- **F4:** The 28-day giving back lives in the rising trend. There the slope on the 14-day gap is -0.231 (t -4.97, 73 cases), against +0.045 (t 0.48, 42 cases) in choppy and -0.001 (t -0.01, 47 cases) in falling.
- **F5:** On the lagging side, the lag carries on only in the choppy trend. There the deeper the 14-day lag, the weaker the next 28 days against the others: lag-side t +2.52 on 42 cases. With a 28-day gap over a 28-day horizon, the lag-side slope is +0.256 (t 2.06, 177 cases), and the weakest fifth fell 3.3 % behind the others (t -1.49, 19 days).

## Ideas
- `133-02.c1_rising-market-relative-fade` (from F3, F4, F1): In a rising market, a coin whose 14-day return is further ahead of, or behind, the average 14-day return of the other coins in its market gives that lead back over the next 28 days, and the wider the gap, the larger the move back toward the group.
- `133-02.c2_choppy-laggard-keeps-falling` (from F5, F2): A coin whose 14-day return has fallen further below the average 14-day return of the other coins in its market keeps falling, only while the market is choppy, over the next 28 days, and the wider that gap, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
