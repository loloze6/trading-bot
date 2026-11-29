---
line: 7.g patterns
backtest: 091-01.c2.b1_modest-rise-fade-more-coins_1d
idea tested: 091-01.c2.b1_modest-rise-fade-more-coins
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4187 USD
---
## Findings
- **F1:** The book does not pay on its own coins. Its Sharpe is -0.29 and its Calmar is -0.08. Its mean daily return on days in a position is -0.028 %, and its trades lose before fees on 9 of 10 coins (FIL -4.0 %, DOT -2.2 %, DOGE -2.1 %, BCH -2.0 % per trade on average). The only exception is GRT, at +0.09 % over 48 trades. The idea's total move per case (+0.19 %) is 0.6 times the 0.32 % cost of a trade, so no change of holding or sizing can make this book pay.
- **F2:** On these coins, in a falling market (60-day return below -10 %), next-day excess returns are not graded by the size of the day's move in 30-day standard deviations:
- **F3:** Where the up day closes inside its range does not separate next-day returns in falling markets:
- **F4:** The 30-day return gives a few isolated readings but no grade:
- **F5:** The rank correlation between the scaled 30-day return and the scaled 5-day excess return is weak and unstable by window. It is positive in only 5 of 18 windows (28 %), with per-window values from -0.52 to +0.50. Within each quintile the correlation stays between -0.14 and +0.06.
- **F6:** The book's mean daily return is about zero in every year:

## Ideas
- No ideas: Across about 60 bins I looked at (move size by trend at 1, 3 and 5 days, close position, weekday, 30-day return in levels and in usual moves, by year, coin and window), the strongest readings are t 2.2 to 2.9 in isolated middle bins that are neither graded nor stable across years and windows (F4, F5). That is what chance gives over that many looks, and the brief's large-rise give-back is not in these coins' bars (F2, F3).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
