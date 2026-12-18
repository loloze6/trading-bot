---
line: 7.c no effect
backtest: 133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce_1d
idea tested: 133-06.b2.b1.b3.d1_agitated-crash-day-laggard-bounce
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.6190 USD
---
## Findings
- **F1:** On the explore half, agitated crash-day laggards (others' mean move ≤ -5 %, coin's lag < 0) rose +2.37 % above the coin's drift the next day (t 2.27, cases of one day together, 134 cases on 85 days), and +2.80 % (t 2.60, 111 cases, 76 days) where the forecast was at least 2. The verdict's +0.35 % (t 0.53) comes from its narrower case rule (a rise of the forecast of 2 points above its lowest level since the last bet) and from the check half, not from the absence of a bounce.
- **F2:** The bounce is the whole market's, not the laggard's. The other coins themselves rose +2.33 % the next day after agitated crash days (288 coin-days). The laggards' next-day return minus the others' average was -0.00 % (t 0.00, 134 cases, 85 days), and crash-day leaders also rose +0.78 % above drift (t 0.93, 154 cases).
- **F3:** The rebound lives in the deepest market falls. On agitated days with the market down 10 % or more, coins rose +4.56 % above drift the next day (t 2.26, 80 cases, 38 days). After falls of 7 to 10 % they moved -0.28 % (t -0.24), and after falls of 5 to 7 % +0.77 % (t 0.70). Across 133 agitated crash days, the market's fall and the next-day move correlate at -0.31.
- **F4:** Only the coins that lagged the crash by the most beat the others afterwards. With a one-day lag of 6 % or more on an agitated crash day, the coin outran the other coins by +4.28 % the next day (t 2.05, 19 cases, 19 days) and rose +8.48 % above its drift (t 2.74). Lags of 3 to 6 % gave +0.35 % against the others (t 0.47), and lags of 0 to 3 % gave -1.15 % (t -0.65).
- **F5:** The same split by quartile agrees. The most-lagging quarter of agitated crash coin-days outran the others by +1.33 % the next day (t 2.16, 72 cases, 56 days). The other three quarters lagged them by -0.90 % to -1.28 % (t -0.64 to -1.84).
- **F6:** In calm markets, crash days give no bounce. All coins rose +0.54 % (t 0.96, 267 cases, 117 days), and laggards rose -0.06 % (t -0.10, 91 cases). This keeps the effect inside the agitated regime the idea names.
- **F7:** The deep-laggard move is many times the cost of a trade. Coins lagging by 6 % or more rose +8.48 % per case against a trade cost of 0.34 %. The tested case set's +0.43 % total move covers the cost only 1.2 times, so the size lives in the deepest lags.

## Ideas
- `133-06.b2.b1.b3.d1.c1_agitated-crash-laggard-catch-up` (from F2, F4, F5, F6, F7): In an agitated market, a coin whose one-day return falls further below the average one-day return of the other coins in its market, on a day those other coins fell sharply, rises more than the other coins over the next day; the larger its lag behind them, the larger its gain over them.
- `133-06.b2.b1.b3.d1.c2_crash-laggard-bounce-by-lag` (from F1, F4, F6, F7): In an agitated market, a coin whose one-day return drops further below the average one-day return of the other coins in its market, on a day when those other coins themselves fell sharply, rises over the next day; the rise grows steeply with how far the coin fell behind the other coins.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
