---
line: 7.g patterns
backtest: 103-03.b2_stretch-age-ten-day-rebound_1d
idea tested: 103-03.b2_stretch-age-ten-day-rebound
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3509 USD
---
## Findings
- **F1:** The tested idea's grading is absent in the explore half: the stretch's age does not grade the coin's excess rise in falling agitated bars, with a day-pooled slope t of 0.05 over 3 days (91 cases, 67 days) and -0.03 over 10 days (27 cases, 19 days), and a top-third minus bottom-third difference of +0.11 % and -0.64 %.
- **F2:** Being long in falling agitated bars is not unusual: the 3-day excess return over the coin's drift is +0.97 % (t 1.27, 91 cases) and the 10-day one is +3.54 % (t 1.15, 27 cases), both indistinguishable from 0.
- **F3:** On the 275 falling agitated coin-days, the book earned less than holding the coins: 0.369 % against 0.547 % a day. Every window's coin mean was positive (w10 +0.38 %, w13 +1.22 %, w14 +0.03 %, w17 +0.67 %), so the book's gain is the regime's drift, not timing.
- **F4:** Across 10 situation features at 3 and 10 days, and 5 volume and volatility features at 3, 5 and 10 days (about 35 tests), no grading stands out. The best was the day's volume relative to its 20-day mean at 10 days (slope t 2.04 on only 16 days, top half minus bottom half +17.2 %), but it is not repeated at 3 days (t 1.10) or 5 days (t 0.59) and points the other way in ETH (correlations ETH -0.02 to -0.82, LTC +0.07 to +0.37).
- **F5:** Short-term volatility (20-day standard deviation of daily returns) gives a 10-day top-third minus bottom-third difference of -23.4 % (Welch t -2.93, 23 cases). Its day-pooled slope t is only -0.81 and its 3-day t is -0.49, so it does not survive pooling or the shorter horizon.
- **F6:** The weekday split of 3-day excess returns ranges from -3.5 % (Thursday) to +6.2 % (Wednesday) on only 12 to 14 cases each. With 3 coins (ETH, LTC, XMR) and 91 cases this is noise.

## Ideas
- No ideas: Across about 35 angles (age, recent returns, close location, range, volume, volatility, distance to recent high and low, weekday, coin, year and window) in falling agitated bars of only 3 coins and 91 three-day cases, no pattern stands out beyond what that many looks produce by chance. The tested age effect itself is flat (F1), and the book's gain is the regime's drift (F3).

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
