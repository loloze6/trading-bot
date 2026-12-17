---
line: 7.b inconclusive
backtest: 133-01.c1.d1.b1_market-lag-rebound-more-coins_1d
idea tested: 133-01.c1.d1.b1_market-lag-rebound-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3810 USD
---
## Findings
- **F1:** In a rising market, coins that lagged the market rebounded the next day only when the market itself fell that day: mean next-day excess +1.13 % (t 1.44, 613 cases on 330 days). When the market rose, the same lags gave -0.16 % (t -0.56, 860 cases on 450 days), and this half dilutes the tested measure to t 1.51.
- **F2:** On market-down days the rebound grows with the lag. Lags under 0.75 usual gaps give +1.12 % (t 0.89, 355 cases), lags of 0.75 to 1.5 give +0.87 % (t 1.38, 193 cases), and lags over 1.5 usual gaps give +1.92 % (t 2.71, 65 cases on 56 days). On market-up days the small lags even continue: -0.49 % (t -1.40, 483 cases).
- **F3:** Fitting the next-day excess on the day's gap and the market's move, rising days only: on market-down days the gap's slope is -0.075 (the gap is given back). On market-up days it is +0.055 (the gap continues). Pooled over all rising days it is +0.036, so the two halves cancel.
- **F4:** Over all rising days, the only lag bucket that reaches the bar is the largest: lags over 3 usual gaps give +4.14 % (t 2.53, 26 cases on 24 days). Buckets under 1 usual gap give +0.25 % and +0.05 % (t 0.33 and 0.13, 1029 cases).
- **F5:** The effect is not drowned by noise in one place only. The market-down rebound is positive in 8 of 9 coins (DOT -0.47 % on 16 cases the exception) and in 4 of 6 years (2016 and 2018 negative, on 15 and 20 cases). It is not tied to the agitation: agitated +0.58 % (t 1.12), calm +0.24 % (t 0.43).
- **F6:** Holding longer does not sharpen the market-down lag rebound. The t is 1.44, 1.14 and 1.11 at 1, 2 and 3 days on non-overlapping grids (613, 334 and 176 cases). The one-day horizon is the right one, and the effect is weaker outside rising markets: choppy +0.49 % (t 0.83), falling +0.17 % (t 0.59).
- **F7:** The tested idea's total move per case is +0.24 %, 0.7 times the 0.34 % cost of a trade. The market-down lags alone carry +1.13 % excess per case before drift, about 3 times that cost. Narrowing to them is also what could make a book pay.

## Ideas
- `133-01.c1.d1.b1.b1_lag-on-market-down-days` (from F1, F2, F3, F5, F6, F7): In a rising market, on a day the crypto market's average move is down and a coin's one-day return falls even further short of it, the coin rises over the next day. The further it fell behind the market that day, relative to its usual gap, the larger the rise.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
