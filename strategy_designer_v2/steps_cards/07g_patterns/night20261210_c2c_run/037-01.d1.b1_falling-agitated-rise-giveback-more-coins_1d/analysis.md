---
line: 7.g patterns
backtest: 037-01.d1.b1_falling-agitated-rise-giveback-more-coins_1d
idea tested: 037-01.d1.b1_falling-agitated-rise-giveback-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3917 USD
---
## Findings
- **F1:** Across every falling-agitated coin-day of the explore windows (not only the signal days), a short held for one day lost on average 0.43 % against the coin's normal drift (t -1.41, 363 cases on 180 days). The regime does not favour shorts; if anything the coin drifts up.
- **F2:** The tested idea's signal does not grade the give-back. Next-day short returns by quintile of the rise in 30-day swings were -1.48 %, -0.18 %, +0.05 %, -0.50 % and -0.61 % (t -1.81 to +0.08, about 67 cases each). The Spearman correlation of the rise with the swing-scaled next-day short return was -0.002. On the book's position days the loss grew with the rise: -0.08 %, -0.18 % and -0.39 % per day by tercile.
- **F3:** None of the seven situation measures I tried gave a short edge in any quintile. These were the 1-, 3- and 10-day swing-scaled return, close location in the day's range, range in swings, distance from the 20-day high, and volume against its 30-day mean. Every quintile mean was ≤ +0.41 %. The only |t| > 3 cells were z10 quintile 3 (-1.53 %, t -3.37, 67 cases) and the 3-day grid z3 quintile 3 (-3.32 %, t -3.46, 21 cases). Both sit in the middle of their measure, not at an end, and they are 2 of about 50 cells looked at.
- **F4:** The longer a coin had been in the falling-agitated regime, the more the next day rose against a short. Next-day short returns by quartile of regime age were -0.14 %, -0.13 %, -0.48 % and -0.97 % (t -1.95 for the oldest, 89 cases on 50 days). On the 5-day grid the two older quartiles gave -5.5 % (t -2.47, 16 cases) and -4.9 % (t -1.89, 18 cases). This points to a long rebound, the opposite side of this research's short-only theme, and it is the kind of falling-agitated long rebound the regime map already holds in five strategies.
- **F5:** The 5-day short over all falling-agitated days lost 2.1 % (t -1.22, 72 cases on 34 days). The 5-day short by 30-day swing was not graded either: -2.5 %, -7.4 % (t -4.19, 17 cases), -0.1 % and +0.7 %. That is one isolated cell on 8 to 15 days.

## Ideas
- No ideas: Across the forecast, the book's positions, the bars by recent return, range, close location, volume, weekday, year, coin, volatility and regime age, no graded pattern favours a short in falling-agitated markets. The few cells that stand out are isolated middle quantiles among about 50 tested, and the one graded pattern (F4) bets long and is already held.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
