---
line: 7.g patterns
backtest: 133-08_monthly-laggard-bought-back_1d
idea tested: 133-08_monthly-laggard-bought-back
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4701 USD
---
## Findings
- **F1:** The tested 30-day lag shows no graded rebound: on the 7-day grid (174 to 175 cases per quintile), the 7-day excess return runs +2.95 % (t 0.80) in the deepest-lag quintile (gap −28 %), then −1.82 %, −1.73 %, +1.25 % and +0.30 % in the furthest-ahead quintile. Scaling the gap by volatility gives the same non-monotone shape (+4.39 % t 1.20, −2.72 % t −2.15, −1.98 %, +0.31 %, +0.95 %). This matches step 5's unusual move of +0.35 % (t 0.77).
- **F2:** A shorter lead fades in choppy markets only. The rank correlation of the 7-day gap to the other coins' average with the next 7-day return against them averages −0.153 over the 7 grid offsets (each between −0.222 and −0.107, about 246 cases each). The 14-day gap gives −0.150 (between −0.181 and −0.119). In rising markets the same correlations are −0.012 (7-day gap) and +0.050 (14-day gap); in falling markets they are −0.027 and +0.027.
- **F3:** The choppy-market fade is graded and two-sided (offset-0 grid, about 50 cases per quintile):
- **F4:** The choppy fade is not uniform and is only moderately sure.
- **F5:** Off the theme, a calendar pattern appears in every trend. The day-averaged next-day return after a Thursday close is +0.75 % (t 2.54, 310 days) and after a Friday close +0.80 % (t 3.33), against +0.06 % to +0.29 % on Saturday, Sunday and Monday. Tuesday, Thursday and Friday minus the other days is positive in 5 of 6 years (2019 t 3.37) and in falling markets (t 2.17). It is not graded, and the map already holds it in rising markets (045-01, late-week gain), so no idea is drawn from it.
- **F6:** The book trails holding:

## Ideas
- `133-08.g1_choppy-weekly-lead-given-back` (from F2, F3, F4, F1): In a choppy market, a coin whose 7-day return has run further ahead of the average 7-day return of the other coins in its market gives that lead back against them over the next 7 days, and one that has fallen further behind them catches up. The wider the 7-day gap either way, the larger the move back.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
