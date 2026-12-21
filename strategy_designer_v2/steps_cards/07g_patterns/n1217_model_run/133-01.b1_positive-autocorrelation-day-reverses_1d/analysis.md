---
line: 7.g patterns
backtest: 133-01.b1_positive-autocorrelation-day-reverses_1d
idea tested: 133-01.b1_positive-autocorrelation-day-reverses
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3981 USD
---
## Findings
- **F1:** The fitted 60-day lag-one coefficient does not grade what follows. Next-day continuation by coefficient quintile is not monotone: -0.18 % (t -1.01, mean coefficient -0.27), +0.06 %, +0.03 %, +0.25 % (t 0.89), then -0.49 % (t -1.65) in the top quintile (mean coefficient +0.09), with about 611 cases each. A positive coefficient is not followed by more continuation than a negative one, so the brief's persistence claim is not seen.
- **F2:** The tested fade earns almost nothing. Its unusual move is +0.04 % per case (t 0.34, 1825 days), 0.005 of the coin's usual 4.97 % daily move. Its total move of +0.05 % is 0.2 times the 0.28 % cost of a trade. The book has a Sharpe of -0.26 and a yearly return of -7.2 % over 10.26 years.
- **F3:** A plain one-day reversal is everywhere but is not graded by the day's size. Continuation is negative in all four quartiles of the day's move in 30-day swings, at -0.25 %, -0.16 %, -0.14 % and -0.20 %, with t between -0.82 and -1.78 and about 1310 cases each.
- **F4:** The strongest reversal is in the coin's highest 30-day volatility quartile. There, continuation is -0.59 % (t -2.78, 1312 cases, not clustered by day) and the next-day excess is +0.50 % (t 2.35). Split by side in the agitated regime, it comes from down days: +0.47 % reversal after down days (t 1.69, 641 days) against -0.15 % after up days (t -0.67, 686 days).
- **F5:** The largest down days (top quartile of the day's move in swings) are followed by a +0.56 % excess next day (t 2.16, 576 cases). Falling agitated days show continuation of -0.44 % (t -2.40, 502 cases). This is the rebound after a sharp fall, which the regime map already holds in falling agitated long (7 strategies).
- **F6:** The reversal is not stable across the record. Day-clustered one-day reversal is +0.02 % in w1-w12 (t 0.17, 1109 days) and +0.32 % in w13-w18 (t 2.01, 605 days).
- **F7:** Weekday effects look like noise. Friday's next-day excess is +0.45 % (t 2.48) beside Wednesday's -0.30 % and Saturday's -0.28 %, and the sign alternates over the week.
- **F8:** The book's worst decile of days (book -1.19 % a day) comes on days the coin rose +0.24 %. Its best decile (+1.53 %) comes on days the coin rose +0.90 %. The book is in a position on 36 % of days, and its losses are fades of moves that kept going up.

## Ideas
- No ideas: About 70 cells were read across the coefficient, the size of the move, volatility, regime, weekday, year, coin, window half and the book's extreme days. None stands out beyond chance for that many looks: the strongest has |t| 2.78, not clustered by day, and it is unstable by window. The one consistent pattern, the rebound after sharp falls in agitated markets, is already held on the regime map (falling agitated long). The brief's own claim, that the fitted coefficient's sign persists, shows no grading at all (F1), so its effect is not in the data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
