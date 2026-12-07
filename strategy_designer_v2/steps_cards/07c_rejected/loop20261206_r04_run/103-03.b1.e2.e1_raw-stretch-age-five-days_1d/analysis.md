---
line: 7.c no effect
backtest: 103-03.b1.e2.e1_raw-stretch-age-five-days_1d
idea tested: 103-03.b1.e2.e1_raw-stretch-age-five-days
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4274 USD
---
## Findings
- **F1:** In the explore half the effect is there: the age slope has a day-clustered t of +2.33 (79 grid cases on 42 days), and old stretches beat young ones by +5.2 % against -0.95 % (Welch t +2.86). On all windows and coins, step 5 found a slope t of +0.23, a Welch t of +1.55 on 365 cases, and an unusual move of -0.54 % per case. So the coins and windows not shown here point flat or the other way. The explore half holds only BTC, LTC, XRP and ZEC; AVAX, LDO, GRT, DOGE, ALGO, AAVE, ADA and CRV are not in it.
- **F2:** The grading is a step that levels off, not a line without a ceiling. The mean 5-day excess return is:
- **F3:** Age carries the effect, not depth or the time since the low. Depth alone has a clustered slope t of -0.44 and the days since the 20-day low have -0.23. With both of them in the regression, age keeps a t of +2.24. The four depth quartiles give +2.3 %, +2.4 %, +1.4 % and +1.8 %.
- **F4:** The age slope is about as sure at short horizons as at 5 days (unclustered t):
- **F5:** Coin by coin, the age slope is positive everywhere but sure on none of the two coins that carry most cases: BTC t +1.06 (32 cases), LTC +1.63 (33), ZEC +2.40 (10). ZEC's mean excess is -0.2 %, against +2.0 % for BTC and +2.6 % for LTC.
- **F6:** The plan's recorded raw age is a noisier measure of the age than the age counted in the window:
- **F7:** Over all windows, the total move per case is +0.12 % against a trade cost of 0.29 % (0.4 times the cost). The book's Sharpe of 0.93 therefore does not come from the age grading. In the explore half alone, the mean total 5-day move in the regime is +3.35 %.

## Ideas
- `103-03.b1.e2.e1.c1_stretch-age-saturating-rebound` (from F1, F2, F3, F6): In a falling, agitated market, the coin's rise over the next 5 days grows with the number of days it has already spent in its current falling, agitated stretch, rising fastest over the stretch's first month and levelling off after it, so the first two weeks trail the coin's normal drift and a stretch of several weeks carries most of the rebound.
- `103-03.b1.e2.e1.c2_stretch-age-next-day-rebound` (from F4, F3, F1): In a falling, agitated market, the coin's rise over the next day grows steadily with the number of days it has already spent in its current falling, agitated stretch.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
