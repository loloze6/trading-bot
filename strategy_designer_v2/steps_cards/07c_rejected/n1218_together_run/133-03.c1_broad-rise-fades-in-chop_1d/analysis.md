---
line: 7.c no effect
backtest: 133-03.c1_broad-rise-fades-in-chop_1d
idea tested: 133-03.c1_broad-rise-fades-in-chop
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4386 USD
---
## Findings
- **F1:** In choppy bars, a coin that rose over 3 days while more than 80 % of the other coins also rose gave back beyond drift: -1.21 % over 1 day (t -2.84, 411 cases), -4.60 % over 5 days (t -2.27, 85 cases) and -5.18 % over 10 days (t -2.48, 36 cases), in the long direction. In other words, the tested give-back is present at the broad end in the explore half, even though the verdict's mean over all 845 cases was -0.02 % (t -0.04).
- **F2:** The give-back appears only when nearly every coin rose. In choppy own-up bars, the 5-day unusual move was +0.82 % (t 0.26, 16 cases) at a share up of 0.65–0.8, -2.00 % (t -0.60, 15) at 0.8–0.95, and -5.16 % (t -2.23, 70) at 0.95–1.0. The 3-day move at 0.8–0.95 was -3.27 % (t -4.24, 26).
- **F3:** The plan's forecast standardises breadth against its last 60 values, which dilutes the cases with the weakest effect into the test. Every own-up choppy bar from a share of 0.65 upward carried a forecast of -2 or lower (share 1.0 for share > 0.8), so the 0.65–0.8 bars, where the move went the other way (+0.82 %), were shorted as hard as the near-unanimous ones.
- **F4:** Within broad choppy rises (share > 0.8), coins whose own 3-day rise was smallest gave back the most over 5 days: -8.16 % (t -2.82, 31 cases) for the small tercile, -4.43 % (t -2.40, 23) for the middle and -1.17 % (t -0.44, 31) for the largest rises.
- **F5:** In choppy bars, the other coins' average 3-day return was negatively rank-correlated with the coin's next unusual move: rho -0.087 at 1 day (p 0.001, 1437 cases) and -0.131 at 5 days (p 0.030, 276 cases). The coin's own 3-day move relative to the market showed no such link (rho +0.060, p 0.32, at 5 days).
- **F6:** The mirror case did not revert. Choppy coins that fell together with more than 80 % of the others falling went on to -2.13 % over 5 days (t -1.06, 79 cases) and -3.19 % over 10 days (t -1.07, 37), so only the broad rise fades.
- **F7:** The broad-rise give-back was spread unevenly across subsets.
- **F8:** The size of the measured idea leaves no room for costs. The verdict's unusual move was -0.02 % per case against a cost of 0.33 % per trade (-0.1 times the cost), and the book's Sharpe was -0.65. Only the broad-end move of F1 (about 4.6 % over 5 days) is many times the cost, so a book can pay only from an idea confined to near-unanimous rises.

## Ideas
- `133-03.c1.c1_near-unanimous-rise-fades-chop` (from F1, F2, F3, F8): In a choppy market, when a coin has risen over the last 3 days together with most of the run's other coins, it gives back part of that rise over the next 5 days, and the give-back grows the closer the share of coins that rose with it comes to all of them.
- `133-03.c1.c2_market-lift-size-fades-chop` (from F5, F1, F6): In a choppy market, when a coin has risen over the last 3 days together with most of the run's other coins, it gives back part of that rise over the next 5 days, more the larger the other coins' average 3-day rise.
- `133-03.c1.c3_laggards-of-broad-rise-fall` (from F4, F1): In a choppy market, when most of the run's coins have risen over the last 3 days, a coin that rose less than they did falls over the next 5 days, more the further its 3-day rise lags the other coins' average rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
