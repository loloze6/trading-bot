---
line: 7.c no effect
backtest: 133-05_one-day-outrun-falls-back_1d
idea tested: 133-05_one-day-outrun-falls-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4802 USD
---
## Findings
- **F1:** The tested fade is not there. The short cases' unusual 2-day move is +0.09 % (t 0.72, cases of one day together, 3081 days, 7799 cases). Its slope on |forecast| is -0.00025, the wrong sign. The largest outruns (z of the 1-day gap above 1.5) went on rising over 2 days, +0.98 % unusual (t 0.87, n 226), which goes against the short bet.
- **F2:** Over the next 1 day the outrun carries on rather than falling back. On the outrun side, the coin's unusual 1-day move rises with the size of the gap by +0.69 % per z (t 2.24, n 3380). The z > 1.5 cases gained +0.90 % (t 1.82, n 487). Part of this is the whole market, though. The other coins' next-day move also rises with the gap, +0.27 % per z (t 2.01). The coin's move against the others rises only +0.25 % per z (t 1.07).
- **F3:** The 1-day carry sits on days the other coins rose together. On those days the slope is +1.30 % per z on the coin's unusual move (t 2.55, n 1591) and +0.72 % per z against the others (t 1.93). When the others fell it is absent or reversed: -0.06 % per z (t -0.22) on the unusual move and -0.36 % per z against the others (t -1.70, n 1789). At 2 days, on the up-market days, the slope is still +1.30 % per z (t 1.32, n 819).
- **F4:** The 1-day carry is also stronger when the outrun day's volume is high (log volume over its 20-day median above 0.3). The slope there is +0.84 % per z (t 1.96, n 1234), against +0.10 % per z (t 0.37, n 2146) on normal volume.
- **F5:** A fall back against the other coins shows only in a falling trend, over 2 days. There the outrun's move against the others falls by -0.57 % per z (t -2.05, n 554). In a choppy trend it falls by -0.56 % per z (t -1.55, n 389), and in a rising trend it rises by +0.41 % per z (t 0.57, n 649). In the falling trend the coin's own unusual move barely moves: -0.23 % per z (t -0.54).
- **F6:** The 2-day relative effect is not stable across windows or coins. Slopes range from -0.81 % per z (w17, t -2.27) to +2.32 % per z (w16, t 1.09), and the coins point both ways. Examples are DOT top cases at -4.0 % (t -1.86) and DOGE top cases at +4.8 % (t 0.93).
- **F7:** As tested, the idea is far too small for the cost of a trade. Its unusual move of +0.09 % is 0.3 times the 0.34 % cost, and its total move of -0.18 % is -0.5 times the cost. The book shows this: Sharpe -1.27, -30.9 % a year. The 1-day carry on up-market days, at +1.30 % per z, is larger than the cost for outruns of 1 z or more.

## Ideas
- `133-05.c1_outrun-carries-in-up-market` (from F2, F3, F4, F7): A coin whose one-day return jumps further above the average one-day return of the other coins in its market, on a day those other coins rise together, keeps rising over the next day; the larger that one-day jump over the group, the larger the next day's rise.
- `133-05.c2_falling-market-outrun-gives-back` (from F5, F6): A coin whose one-day return jumps further above the average one-day return of the other coins in its market falls back over the next 2 days against the average of those other coins, and the larger that one-day jump over the group, the larger the fall against them, only while in a falling market.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
