---
line: 7.d confirmed, not profitable
backtest: 140-01.b1_heavy-volume-up-bar-more-coins_4h
idea tested: 140-01.b1_heavy-volume-up-bar-more-coins
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.5229 USD
---
## Findings
- **F1:** The effect lives only in rising markets. Heavy-volume up-bar cases (non-overlapping 6-bar grid, explore half) beat the coin's normal 6-bar drift by +1.086 % (t 2.07, 1033 cases on 650 days) when the coin's trend is rising. They beat it by only +0.010 % (t 0.03, 784 cases) when choppy and +0.023 % (t 0.09, 962 cases) when falling.
- **F2:** The rising regime alone earns nothing without the idea's signal. In rising markets, light-volume up bars beat the drift by only +0.063 % (t 0.24, 4656 cases), against +1.086 % for heavy-volume up bars in the same regime. Rising light bars earn +0.3 bps against +76.1 bps for rising heavy bars, measured on the first up bar of each grid cell. A rising trend is the market the theory needs: buyers keep arriving and late followers chase a coin already going up.
- **F3:** The failed measures change when the book is read on rising days only. There, its Sharpe is 1.478 against holding's 1.452 (+0.026), and its Calmar is 1.94. On all days of this half the Sharpe is 1.336 against holding's 1.364 (-0.028) and the Calmar is 1.79. On falling days the book's Sharpe is only 0.614 and its Calmar 0.695. Per day the book earns 14.26 bps on rising coin-days, against 6.39 on falling and 4.44 on choppy ones.
- **F4:** The deepest fall was -22.3 % over 176 days, in w11 to w12. The book lost on every trend inside it: -24.7 bps/day on rising days (280 days, coin -84 bps), -10.6 on falling days (575) and -7.6 on choppy days (225). The rising-only chain still falls -27.3 %, so the regime raises the Calmar through the return more than by removing the fall.
- **F5:** Among heavy-volume cases, the coin's prior 5-day return grades the move. By quintile of that return, the excess 6-bar return is -0.26 %, -0.34 %, +0.42 %, +0.58 % and +1.83 % (top quintile t 1.92, 596 cases). Light up bars in the same quintiles earn +26.9, -32.1, -8.5, -1.6 and -9.7 bps, so a strong 5-day rise alone does not earn. Heavy bars in the top quintile earn 137.9 bps against -9.7 bps for light bars.
- **F6:** The volume ratio does not grade the move as the book sizes it. Ratio quintiles of heavy cases give +0.70 %, -0.09 %, +0.75 %, -0.03 % and +0.89 %, with no clear order. Inside rising markets, the ratio terciles (median ratio 2.19, 2.78, 4.27) give 156.6, 58.0 and 13.4 bps, the heaviest bars weakest. The book's log-ratio sizing therefore puts most money on the weakest cases.
- **F7:** The move is a 24-hour move. In rising markets the 12-bar excess return of heavy cases falls to +0.316 % (t 0.68), against +1.086 % over 6 bars. Over all regimes, heavy cases' total 6-bar move is +0.45 % against a 0.31 % cost per trade. In rising markets it is +1.525 % per case, about 5 times the cost.

## Ideas
- `140-01.b1.d1_heavy-up-bar-rising-market` (from F1, F2, F3, F7): In a rising market, a rising 4-hour bar traded on volume heavy against the coin's average 4-hour volume of the past 5 days is followed by a further rise over the next 24 hours. The heavier its volume against that average, the larger the rise.
- `140-01.b1.d2_heavy-up-bar-after-5-day-rise` (from F5, F6, F7): A rising 4-hour bar traded on volume heavy against the coin's average 4-hour volume of the past 5 days is followed by a further rise over the next 24 hours. The larger the coin's 5-day return before that bar, the larger the rise.
- `140-01.b1.d3_rising-market-heavy-up-momentum` (from F1, F2, F5, F6): In a rising market, a rising 4-hour bar traded on volume heavy against the coin's average 4-hour volume of the past 5 days is followed by a further rise over the next 24 hours. The larger the coin's 5-day return before that bar, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
