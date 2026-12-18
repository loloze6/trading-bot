---
line: 7.g patterns
backtest: 133-03.a1_yield-rise-catch-up-all-coins_1d
idea tested: 133-03.a1_yield-rise-catch-up-all-coins
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4227 USD
---
## Findings
- **F1:** The tested book never held a position in the explore half: the share of bars with a non-zero allocation is 0.0, and the verdict counts only 6 cases on 2 distinct days. The joint condition (a 2-year yield 20-day rise of at least 0.46 points, with the coin's 20-day return at or above 0) almost never occurs, so the book (Sharpe -0.035, 0.007 trades per day) says nothing about the theory.
- **F2:** Across all bars the coin's drift-removed move is not graded by the yield's 20-day change at any horizon tested. The slope of the day-mean unusual move on the 20-day yield change has t 0.10 at 5 days (375 days), 0.36 at 10 days (185 days) and -0.20 at 20 days (90 days). The 5-day yield change against the next 5 days gives t 0.90 (429 days). The 20-day yield change against the coin's same 20-day return gives t 0.49 (109 days), so there is no same-day pricing to be delayed either.
- **F3:** Only the top quintile of 20-day yield change (mean +0.134 points) is followed by a 10-day unusual move of -5.97 % (t -2.13, 41 days), and it is not stable by year. It is +2.65 % in 2016 and +2.80 % in 2017, then -17.3 % in 2018, -19.5 % in 2019 and -4.25 % in 2021. At 20 days the same quintile gives -8.4 % with t -1.22 (17 days). Among roughly 30 angles read, this one cut is not distinct from chance.
- **F4:** Within the yield's 20-day slope by regime, no cell stands out. The extremes are falling agitated (t -1.47 on 8 days) and choppy calm (t 1.06 on 18 days).
- **F5:** The coin's own 20-day return, scaled by its volatility, grades the next 5-day unusual move with slope 0.0159 (t 2.57, 375 days). The top quintile gives +2.41 % (t 1.60) and the second quintile -1.81 % (t -2.87). This is plain trend continuation, which the regime map already holds many times over (rising calm 27 long, rising agitated 10 long, 82 long books acting in every regime). It is not a discovery.
- **F6:** The other bar patterns are not distinguishable from chance given how many angles were read:

## Ideas
- No ideas: The yield's 20-day change does not grade the coins' next 5, 10 or 20 days anywhere (F2, F4), and its one extreme-quintile effect flips sign by year (F3). The only graded bar pattern found is trend continuation already held by the portfolio (F5), and the rest stays within chance after about 30 angles: yield quintiles and slopes at 5, 10 and 20 days, regimes, scaled daily moves by decile, weekday, year and window (F6).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
