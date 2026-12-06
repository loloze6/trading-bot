---
line: 7.g patterns
backtest: 040-02.b1_calm-downtrend-falls-continue-all-coins_1d
idea tested: 040-02.b1_calm-downtrend-falls-continue-all-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5199 USD
---
## Findings
- **F1:** In falling calm bars on the non-overlapping 3-day grid of windows w1 to w18, the short excess decline beyond each coin's drift is +0.62 % per case (t 1.17, days taken together, 306 cases), and it does not sharpen at other horizons: 1 day +0.20 % (t 1.07, 928 cases), 5 days +1.07 % (t 1.15, 181), 10 days +1.80 % (t 0.90, 90).
- **F2:** The scaled 3-day fall grades in the idea's direction, but only weakly: Spearman rho −0.155 between the scaled return and the short excess (243 cases); the largest-fall quintile gains +2.32 % (t 1.74), and the second quintile gains +3.20 %, more than the largest.
- **F3:** No other measure of the bars stands out among the ten tested (the scaled 1-, 10- and 20-day returns, the close's place in the day's range, the day's width, the 20-day drawdown, the rise off the 20-day low, the distance to the 50-day mean, the volume change):
- **F4:** The age of the falling calm spell looks graded at first, but that grading comes from spells that started before their window:
- **F5:** The result changes sign across periods and coins:
- **F6:** The book's largest days are the coin's largest moves against a held short:

## Ideas
- No ideas: Across about fifteen bar measures, four horizons, the regime's age, weekdays, years, coins and the book's extreme days, no pattern in falling calm short cases reaches a t that stands out from the many angles tried: the best are t 2.17 for regime age, which falls to 1.51 once spells cut by their window's start are removed, and t 1.88 for drawdown depth. Each case's move is also small against the 0.32 % cost of a trade.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
