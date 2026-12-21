---
line: 7.b inconclusive
backtest: 140-01_heavy-volume-up-bar-continuation_4h
idea tested: 140-01_heavy-volume-up-bar-continuation
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.7583 USD
---
## Findings
- **F1:** The tested effect points the idea's way but is too small for this data to show. In the explore half the excess return over the coin's normal drift is positive at every horizon, with no horizon reaching t 2 (6 bars: +0.25 %, t 1.36, 1596 days; 18 bars: +0.56 %, t 1.89; 36 bars: +0.58 %, t 1.33). Its strength is 0.033 of a usual move, under the 0.05 of real ideas.
- **F2:** The size of the bar's own rise grades the move that follows. Signal bars in the top fifth of their rise (a mean of 3.1 usual 1-bar moves) are followed over 6 bars by +17.9 % of a usual move (t 2.94, 548 days) and over 18 bars by +1.59 % (t 2.38). The lower four fifths sit between -2.9 % and +3.5 % of a usual move (|t| < 1). The day-clustered slope on the bar's rise has t 2.03.
- **F3:** Heavy volume alone grades the move weakly once the cases of one day are taken together. The day-clustered slope of the 6-bar strength on the log volume ratio has t 1.22 (the plain t of 5.73 counts same-day cases as independent). The five volume fifths are not ordered (-0.04 %, +0.09 %, +0.46 %, +0.08 %, +0.66 %, none with t above 1.7).
- **F4:** Within the middle and heaviest volume thirds, the continuation appears on the bars with the largest rise (+0.85 %, t 2.15; +0.89 %, t 1.06), against -0.28 % to +0.38 % for smaller rises. Volume and bar rise are only loosely linked (correlation 0.24).
- **F5:** The continuation lives in a rising market. Signal bars in a rising trend gain +0.62 % over 6 bars (t 1.76, 917 days), against -0.08 % in a choppy and +0.04 % in a falling trend. Inside the rising trend, the third with the largest bar rise gains +1.83 % (t 2.31, 424 days) and the other two thirds -0.16 % and -0.08 %.
- **F6:** The effect differs by coin and year, which a larger sample would average. Among the coins tested on the most windows, it is positive on XRP (+1.00 %, t 2.45), BTC (+0.23 %, t 1.61) and ZEC (+0.37 %, t 1.30), near zero on LTC and BCH, and negative on the short-history GRT and DOT. By year it is +1.84 % in 2017 (t 2.90) and between -0.19 % and +0.36 % in other years.

## Ideas
- `140-01.b1_heavy-volume-up-bar-more-coins` (from F1, F6): A rising 4-hour bar traded on volume heavy against the coin's average 4-hour volume of the past 5 days is followed by a further rise over the next 24 hours. The heavier its volume against that average, the larger the rise.
- `140-01.b2_big-heavy-volume-up-bar-continues` (from F2, F3, F4): A rising 4-hour bar traded on volume heavy against the coin's average 4-hour volume of the past 5 days is followed by a further rise over the next 24 hours; the larger the bar's rise against the coin's usual 4-hour move, the larger the further rise.
- `140-01.b3_rising-market-big-up-bar-continues` (from F2, F5): In a rising market, a rising 4-hour bar traded on volume heavy against the coin's average 4-hour volume of the past 5 days is followed by a further rise over the next 24 hours; the larger the bar's rise against the coin's usual 4-hour move, the larger the further rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
