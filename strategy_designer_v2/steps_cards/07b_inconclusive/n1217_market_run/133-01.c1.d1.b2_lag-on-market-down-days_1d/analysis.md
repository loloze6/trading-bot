---
line: 7.b inconclusive
backtest: 133-01.c1.d1.b2_lag-on-market-down-days_1d
idea tested: 133-01.c1.d1.b2_lag-on-market-down-days
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3651 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but falls short of the bar. On the explore half, the 786 cases (415 days) give a mean excess next-day return of +1.13 % with t 1.67, against the verdict's +0.48 % with t 1.39 on 1,864 cases. So the effect is positive, and its uncertainty is too large for this set of coins to show it clearly.
- **F2:** The effect is graded as the idea says. The top quartile of forecasts gives +1.95 % with t 2.89 (196 cases), the next two quartiles give -0.77 % (t -1.29) and +0.91 % (t 1.31), and the verdict's own median split passed (+0.39 %).
- **F3:** The effect is spread thinly across coins rather than carried by one. Seven of nine coins have a positive mean (TRX +2.80 % with t 2.30, ATOM t 1.62, BCH t 1.45, ADA t 1.19), and only LTC is slightly negative (-0.21 %, t -0.44, 202 cases). Each coin has 23 to 202 cases, too few alone, so more coins should help the evidence.
- **F4:** The situation behaves as the theory says. In a rising trend, a lag on a market down day is the strongest of the four lag/lead cases (+1.00 %, t 1.47, 755 cases). The same lag on a market up day reverses not at all (-0.44 %, t -1.37, 1,051 cases), and the same down-day lag is weaker in choppy (+0.42 %, t 0.81) and falling trends (+0.30 %, t 1.11).
- **F5:** The one-day horizon is where the effect shows. On their own grids the 2-, 3- and 5-day horizons give t 0.46, 0.53 and -0.98, against t 1.67 at one day. Widening the horizon or the regime would not help; adding cases would.

## Ideas
- `133-01.c1.d1.b2.b1_lag-reversal-more-coins` (from F1, F2, F3, F4, F5): In a rising market, on a day the crypto market's average one-day move is down and a coin's one-day return falls further than the market's, the coin rises over the next day. The further it fell behind the market that day, relative to its usual gap, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
