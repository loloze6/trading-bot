---
line: 7.e profitable but not proven
backtest: 092-01.e1.e2_shallow-pause-after-climb_4h
idea tested: 092-01.e1.e2_shallow-pause-after-climb
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4569 USD
---
## Findings
- **F1:** The tested idea's own grading is absent. Among run-ending down bars in the rising-calm profile, the 18-bar unusual move by quartile of dip depth runs -0.07 %, +0.38 %, +0.17 %, +0.32 % (t all under 0.6, about 89 cases each), with no rise toward the milder dips. The verdict's upper-minus-lower forecast difference was -0.09 %.
- **F2:** Most of the book's gain is the market's own rise, not timing. Per coin-day, the book gains 0.082 %, of which 0.049 % comes from the coins' normal drift on the position held and 0.034 % is timing (t 1.80). The book is long 100 % of the time and in a position on 25 % of coin-days.
- **F3:** A few long holds carry the book. Its 133 longest trades (mean 21 days) sum to +2025 % of the +2245 % net total, while the 206 shortest (mean 1.5 days) sum to +33 %. The top 27 trades hold +1426 %, 12 of them on ETH and 12 in 2020. This is the book staying long through calm rising stretches, a box the map already fills with 9 long specialists.
- **F4:** The gain is uneven over time. The book earns 1.92 against a market part of 1.04 in 2020, but only 0.08 against 0.78 in 2021. In w18 it lost 0.45 while its market part was +0.54. In 2018 it was positioned on 4 % of days and earned -0.16.
- **F5:** What predicts the 3-day move is the brief's original measure, the run's count of up bars, not the dip or the run's gain. Over all run-ending down bars, the move was regressed on both the count and the run's volatility-scaled gain.
- **F6:** The 18-bar unusual move turns from negative after short runs to positive after long ones.
- **F7:** The long-run continuation is not limited to one trend. For runs of 4+ the 18-bar unusual move is +1.57 % in rising markets (t 1.76, 101 cases), +2.33 % in falling (t 1.65, 52 cases) and +0.48 % in choppy (t 0.78, 158 cases). Among coins with runs of 5+, it is positive on BTC (+0.89 %, 50 cases) and ETH (+2.76 %, 34 cases) and about flat on XMR (-0.08 %, 36 cases).

## Ideas
- `092-01.e1.e2.e1_up-bar-count-continuation` (from F5, F6, F7, F1): When an unbroken run of rising 4-hour bars ends with its first down bar, the coin rises over the next three days, and the more rising bars the run held, the larger that rise, whatever the size of the run's gain.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
