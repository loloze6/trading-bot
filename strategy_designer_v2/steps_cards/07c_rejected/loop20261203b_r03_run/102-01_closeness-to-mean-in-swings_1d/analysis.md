---
line: 7.c no effect
backtest: 102-01_closeness-to-mean-in-swings_1d
idea tested: 102-01_closeness-to-mean-in-swings
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3782 USD
---
## Findings
- **F1:** Closeness to the 200-day mean does not grade the next days' excess return in rising agitated bars. On the explore half's non-overlapping 5-day grid (115 cases, 3 coins: ETH, XMR, XRP), the Spearman rho of closeness against the excess return is -0.003 over 1 day, -0.124 over 5 days, -0.130 over 10 days and -0.010 over 20 days, with regression t of -0.23, -0.68, -0.45 and +0.69. This agrees with step 5's slope t of +0.019 (213 days, 559 coin-bars).
- **F2:** The nearest pullbacks did worse than the rest, not better. The nearest quarter (gap about 3.1 usual swings, 29 cases) had mean excess returns of -3.1 % over 5 days, -3.4 % over 10 days and -4.3 % over 20 days. These cases came after a 20-day return of -11.4 % on average. The two middle quarters had +3.5 % / +6.1 % / +19.9 % (gap 8.1 swings) and -0.6 % / -1.5 % / +0.5 % (gap 13.8 swings).
- **F3:** In this regime the market rewarded recent strength. By quarters of the 20-day return (about 25 cases each, from -19.6 % to +54.3 %), the excess return over 5 days rises from -3.1 % to +0.5 %, +3.8 % and +3.6 %. Over 10 days it moves from -7.5 % to +2.4 %, +12.5 % and +5.6 %. Spearman rho is +0.15 over 5 days and +0.15 over 10 days, with regression t of 0.75 and 0.99, so this is weak evidence.
- **F4:** The 5-day return measured in the coin's 30-day usual swings grades the same way. By its quarters (27 to 28 cases each, from -0.72 to +1.40 swings), the excess 5-day return goes -2.7 %, -0.2 %, +0.6 %, +2.6 %, and the excess 20-day return goes -1.3 %, +0.3 %, +13.9 %, +13.9 %. Rho is +0.09 / +0.10 / +0.17 over 5 / 10 / 20 days, with t of 1.46 / 1.29 / 1.41, about 100 to 110 cases.
- **F5:** The regime as a whole carried the gain, not the closeness. On the grid, the mean forward return in rising agitated bars was +1.6 % over 5 days, +3.6 % over 10 days and +9.4 % over 20 days, against +1.2 %, +2.4 % and +5.3 % on all bars. This fits step 6's informative result: a Sharpe of 0.087 that is only 0.015 above holding, and 0.75 bps a day on days in a position.
- **F6:** The excess return per window swings widely. In the regime it was +1.8 % (w14, 10 cases), -0.9 % (w15, 24), +5.3 % (w16, 50) and -7.5 % (w17, 31). Per coin over 5 days it was +0.9 % for ETH, +0.9 % for XMR and -1.9 % for XRP. The sample is thin and the timing is unstable.

## Ideas
- `102-01.c1_shallow-pullbacks-rise-more` (from F2, F4, F1): In a rising, agitated market, the larger a coin's 5-day return measured in units of its usual daily swing over the past 30 days (the shallower its pullback, or the stronger its push), the larger its rise over the next 10 days.
- `102-01.c2_agitated-uptrend-momentum-continues` (from F3, F2, F5): In a rising, agitated market, the larger a coin's 20-day return, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
