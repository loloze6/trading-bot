---
line: 7.c no effect
backtest: 037-01.b1.b1_agitated-chop-falls-continue_1d
idea tested: 037-01.b1.b1_agitated-chop-falls-continue
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4141 USD
---
## Findings
- **F1:** The tested situation is rare and the test is thin. Choppy agitated bars give only 61 non-overlapping 10-day grid cases on the explore windows, 20 of them with both a 5-day fall and a 20-day fall. On those 20, the slope of the 10-day excess return on the 5-day fall in swing units is +7.6 % per unit with t 0.78, and the mean excess is +1.73 % (t 0.31). That is no continuation.
- **F2:** After 5-day falls in choppy agitated markets, the coin rose more than its normal drift rather than falling. The mean excess was +1.71 % over 5 days (54 cases, t 0.86) and +2.40 % over 10 days (25 cases, t 0.54). The deepest fifth of 5-day falls (-2.88 to -0.65 swings) was followed by +4.13 % over 5 days (23 cases, t 1.07).
- **F3:** Where the plan's own condition holds (a 5-day fall and a 20-day fall), the grading points to a rebound on the shorter grids. The slope is -4.06 % per swing unit over 3 days (58 cases, t -1.65) and -5.33 % over 5 days (38 cases, t -1.44). Larger falls were followed by relatively higher prices, the opposite of the idea.
- **F4:** The relation is not stable across years. The yearly correlation between the 5-day fall and the next 5-day excess return is +0.65, -0.74, +0.15, +0.22 and -0.57 for 2017 to 2021. The case means by coin range from +0.44 % (ZEC, 15 cases) to +4.41 % (ETH, 6 cases), all positive, so no coin shows continuation.
- **F5:** The only falling pockets are not graded, so no graded idea can be built on them. They are the middle bands of the 20-day decline:
- **F6:** The book confirms it: Sharpe -0.69 on the regime's days (6 % of coin-days), and -13.52 bps a day on days in a position. The total move per case of -1.82 % comes mostly from the coin's normal drift (-1.36 %), against a cost of 0.31 % per trade.

## Ideas
- No ideas: the theme's effect is not in the data. In choppy agitated markets, multi-day falls were followed by flat to slightly higher prices, and the grading pointed the other way (F2, F3). The only pockets that fell were not graded and were unstable (F4, F5), so nothing on the short side here is something a trader could act on.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
