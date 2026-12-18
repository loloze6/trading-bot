---
line: 7.c no effect
backtest: 133-03_laggard-keeps-lagging-rising-leaders_1d
idea tested: 133-03_laggard-keeps-lagging-rising-leaders
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4564 USD
---
## Findings
- **F1:** When the top three coins rose and this coin trailed them by at least 0.10 log over 5 days, the coin's next 5-day return against the market average, net of its own mean relative return, was +0.005 % (t 0.01 by day, 492 cases on 155 days), and its slope on the gap was +0.054 (t 0.73), so a wider gap brought no further lag. Over 10 days it was +0.53 % (t 0.47, 233 cases) and over 20 days +3.07 % (t 0.79, 92 cases).
- **F2:** In those same rising-leader cases the coin's own raw return was +2.75 % over 5 days, +7.9 % over 10 and +16.5 % over 20. Its return against the market sat near zero, so the market's rise carried it along. The short book bet against that rise (total move −0.91 % per case in its direction, −3.4 times the 0.27 % trade cost) and lost: Sharpe −1.02, yearly return −28.2 %.
- **F3:** The rising-leader lag shows only over 1 day: −0.21 % against the market (t −2.28, 2516 cases on 784 days). It does not grow with the gap (slope +0.0004, t 0.05), and it is smaller than the 0.27 % cost of a trade.
- **F4:** The mirror case, where the three weakest coins fell and this coin stood at least 0.10 log above them over 5 days, points the catch-up way. The coin then lagged the market by −0.94 % over 5 days (t −1.84, 314 cases on 153 days), −2.10 % over 10 days (t −1.46, 146 cases) and −5.91 % over 20 days (t −1.09, 59 cases). Its slope on the gap was negative at every horizon (−0.013, −0.030 and −1.36, the last with t −1.91).
- **F5:** That falling-leader catch-up is not monotone in the gap: over 10 days the quartiles give −0.52 %, −4.76 %, +3.38 % and −6.39 %. It is also uneven by coin: over 20 days DOGE gives −32.1 % on 5 cases and XRP −17.3 % on 9, against ETH +7.4 % and ALGO +7.2 %. Over 5 days it is negative in every trend: rising −1.21 % (t −1.50, 201 cases), choppy −0.78 % and falling −0.99 %.
- **F6:** Among the rising-leader cases, agitated markets gave −1.30 % against the market over 5 days (t −1.32, 215 cases) and calm markets −0.05 % (t −0.08, 135 cases). This is the persistence direction, but too weak to tell from zero.

## Ideas
- `133-03.c1_holdout-follows-falling-leaders` (from F4, F5): When the coins that fell most in the market over the past 5 days fell far more than this coin, the coin's return over the next 10 days falls below the market's average return, and the further it stood above those falling leaders, the further it falls behind.
- `133-03.c2_laggard-lags-in-agitation` (from F1, F2, F6): When the coins that rose most in the market over the past 5 days rose far more than this coin, in an agitated market, the coin's return over the next 5 days falls further below the market's average return, and the wider the gap, the further it falls behind.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
