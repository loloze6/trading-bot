---
line: 7.g patterns
backtest: 137-02_deep-heavy-breakout-delayed-follow_4h
idea tested: 137-02_deep-heavy-breakout-delayed-follow
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4993 USD
---
## Findings
- **F1:** Among breakout bars spaced at least 3 bars apart, the deepest-and-heaviest third-by-third cell gains +0.714 % over the coin's 3-bar mean (t 3.06, 873 cases, 548 days); every other cell is at or below +0.33 % with |t| < 1.4, apart from the shallow-and-light cell. On the 3-bar grid the same corner gains +1.892 % (t 2.88, 539 cases, 344 days).
- **F2:** Ranking breakouts by depth-rank times volume-rank shows the effect is convex, not linear. Quintiles 0 to 3 have 3-bar excess of -0.386 %, -0.030 %, -0.029 % and +0.114 %, while quintile 4 has +0.735 % (t 3.15). Over 6 bars quintile 4 has +1.141 % (t 1.82).
- **F3:** The deep-and-heavy corner's total move is +0.887 % over 3 bars and +1.423 % over 6 bars (877 cases). That is 2.9 and 4.6 times the 0.31 % trade cost. Over all bets the tested idea's total move was +0.20 % (0.6 times the cost).
- **F4:** The deep-and-heavy corner is positive in each year from 2016 to 2021 (+0.03 % to +1.10 %; t 2.13 in 2018 and 3.08 in 2020). It is positive on 8 of 11 coins, with t above 2 on ADA (+1.71 %), BCH (+1.06 %) and XRP (+1.36 %).
- **F5:** Shallow-and-light breakouts fall afterwards. The bottom score quintile shows excess of -0.267 % over 4 h (t -3.25), -0.386 % over 12 h (t -2.55), -0.583 % over 24 h (t -2.32) and -0.864 % over 48 h (t -2.43). The shallow-and-light cell shows -0.352 % over 3 bars (t -2.07, 743 cases, 505 days).
- **F6:** The book earned 10.5 bps a day against 35.9 bps for holding, with a correlation of 0.53 over 2174 days. Most bets came from breakouts outside the deep-and-heavy corner, which earn about nothing (F1, F2).
- **F7:** Other angles did not stand out once the number of cuts I looked at is taken into account (roughly 100 cells), so I propose no idea on them:

## Ideas
- `137-02.g1_weaker-leg-breakout-continuation` (from F1, F2, F3, F4, F6): After a 4-hour bar closes above the coin's highest price of the previous 24 hours, the price rises over the next 12 to 24 hours. The rise grows with the weaker of two measures: how far the close clears that high, against the coin's average 4-hour range over the past 5 days, and how heavy the bar's volume is against its bars of the past 5 days.
- `137-02.g2_shallow-light-breakout-fades` (from F5, F2): After a 4-hour bar closes above the coin's highest price of the previous 24 hours, the price falls over the next 12 to 48 hours. The fall is larger the shallower the close clears that high, against the coin's average 4-hour range over the past 5 days, and the lighter the bar's volume against its bars of the past 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
