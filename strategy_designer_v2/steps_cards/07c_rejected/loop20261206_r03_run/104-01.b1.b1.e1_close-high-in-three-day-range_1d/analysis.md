---
line: 7.c no effect
backtest: 104-01.b1.b1.e1_close-high-in-three-day-range_1d
idea tested: 104-01.b1.b1.e1_close-high-in-three-day-range
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4191 USD
---
## Findings
- **F1:** The tested effect is absent: on the rising agitated non-overlapping 3-day grid, the slope of the excess 3-day return on the 3-day range position has a day-clustered t of 0.69 in the verdict (1373 cases, 591 days) and 0.60 in the explore half (497 cases, 283 days), and the range width says nothing either (t 0.50).
- **F2:** The market's response to the 3-day range position is U-shaped rather than rising: by position quintile the excess 3-day return is +1.04 % at the bottom (t 0.98, 100 cases), −0.59 % and −0.52 % in the two middle quintiles, +0.83 % in the fourth and +2.08 % at the top (t 2.00, 100 cases).
- **F3:** The distance of the close from the middle of its recent range, on either side, predicts the rise. Over the 3-day range it gives day-clustered t of 2.52 at 3 days (497 cases), 2.73 at 5 days (297 cases, 170 days) and 2.45 at 10 days (145 cases, 84 days). Over the 10-day range it gives t 2.74 at 3 days and 2.63 at 5 days.
- **F4:** The same distance holds across most coins: the Spearman rho at 3 days is positive on 5 of 6 coins (DOGE 0.48, BCH 0.31, BTC 0.23, ETH 0.09, ZEC 0.01) and negative on ATOM (−0.23).
- **F5:** The tested idea holds only when the 3-day range is narrow against the coin's usual swing. In the narrowest third of range widths, the position slope is +0.033 (t 2.04, 166 cases), against +0.015 (t 1.01) in the middle third and −0.021 (t −1.21) in the widest third. The position × narrowness term has t 2.15.
- **F6:** Over a longer stretch and horizon the top side carries the move. A close in the top third of its 10-day range is followed by +2.42 % excess over 5 days (t 1.82, 110 cases), against −1.80 % and −1.80 % for the lower two thirds. A close in the top third of its 20-day range is followed by +4.61 % excess over 10 days (t 1.84, 49 cases).
- **F7:** Removing the middle of the range would enlarge the idea's size well past the cost of a trade. The verdict's unusual move is +0.40 % per case against a 0.33 % cost per trade, while the outer quintiles of F2 carry about +1.0 % to +2.1 % per case and the middle quintiles about −0.55 %.

## Ideas
- `104-01.b1.b1.e1.c1_range-extreme-close-lifts` (from F2, F3, F4, F7): In a rising, agitated market, the farther a coin closes from the middle of its high-to-low range over the last 3 days, toward either the top or the bottom, the larger its rise over the next 5 days.
- `104-01.b1.b1.e1.c2_high-close-in-tight-range` (from F1, F5): In a rising, agitated market, the nearer a coin closes to the top of its high-to-low range over the last 3 days, the larger its rise over the next 3 days, the more so the narrower that 3-day range is against the coin's usual daily swing.
- `104-01.b1.b1.e1.c3_high-close-ten-day-range` (from F3, F6): In a rising, agitated market, the nearer a coin closes to the top of its high-to-low range over the last 10 days, the larger its rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
