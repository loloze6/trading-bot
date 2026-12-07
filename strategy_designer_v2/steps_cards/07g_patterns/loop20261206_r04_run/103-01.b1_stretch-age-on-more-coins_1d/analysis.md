---
line: 7.g patterns
backtest: 103-01.b1_stretch-age-on-more-coins_1d
idea tested: 103-01.b1_stretch-age-on-more-coins
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.3595 USD
---
## Findings
- **F1:** On the 79 non-overlapping 5-day grid cases in falling agitated bars of the explore half (BTC 32, LTC 33, ZEC 10, XRP 4), the age of the current falling agitated stretch is the only one of 11 features with a clear gradient. The top age tercile beat the coin's 5-day drift by +5.99 %, the bottom tercile by -1.61 % (Welch t 2.77, Spearman 0.28, p 0.013). Age here is counted within each window, so it is a lower bound. This is the tested idea's own effect, and a p of 0.013 among 11 angles does not stand out after the number of looks. It is weaker on the full test: older minus younger t 1.55, unusual move per case -0.54 % with t -0.49.
- **F2:** Depth and the time since the last low do not grade the next 5 days, so the brief's claim that age and not depth carries the effect is not contradicted. Top minus bottom tercile: 20-day drawdown t 0.63, 60-day-free 20-day return t 0.53, 5-day return t 0.41, days since the 20-day low t -0.24.
- **F3:** Swings and bar shape do not grade the next 5 days either. Top minus bottom tercile: 10-day volatility t -0.66, 10/60-day volatility ratio t 1.07, close position in the day's range t 0.96, relative range t -0.05, relative volume t -0.10, last day's return t 1.56.
- **F4:** Across all in-regime cases, the mean 5-day excess over drift is +2.02 % (t 1.80, n 79), but it rests on 6 windows, with 37 of the 79 cases in w17. The weekday means (8 to 14 cases each, from -5.0 % to +9.9 %) are too thin to read.
- **F5:** Per trade, the book's edge is below its cost. The tested idea's total move per case is +0.12 % against a trade cost of 0.29 % (0.4 times), and its unusual move is -0.54 % (-1.8 times the cost). The book's +44.5 % a year comes mostly from the coins' drift in the regime: its Sharpe is only 0.06 above holding's.

## Ideas
- No ideas: Across 11 bar features, weekday and window in falling agitated bars, only the tested idea's own stretch-age gradient appears (F1), and with this many looks and its weak full-test t it does not stand out enough to count as a new pattern. Depth, recency of the low, volatility, bar shape and volume show nothing (F2, F3), so no idea is supported.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
