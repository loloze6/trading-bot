---
line: 7.c no effect
backtest: 103-02.g1.d2_calm-chop-wide-down-day-lift_1d
idea tested: 103-02.g1.d2_calm-chop-wide-down-day-lift
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3890 USD
---
## Findings
- **F1:** In choppy calm markets the coins drifted below their normal drift at every horizon, whatever the day's width or direction: the mean excess return was -0.43 % at 3 days (t -0.55, 146 grid cases), -1.02 % at 5 days (t -1.10, 88 cases) and -3.34 % at 10 days (t -1.95, 46 cases). The tested long bet therefore stood against a market that leaned lower, and its level came out at +0.55 % with t 0.99 over 439 cases.
- **F2:** At 5 days the width grading the idea claims is present. The slope of the 5-day excess return on the day's range over its 20-day mean range is positive with t 2.14 (88 cases), and on down days alone it is positive with t 2.46 (53 cases). Down days in the third and widest quarters of width gained +3.29 % (t 2.04, 15 cases) and +1.26 % (t 1.07, 14 cases), against -5.52 % (t -2.21, 13) and -7.04 % (t -2.50, 11) for the two narrowest quarters.
- **F3:** At the plan's 3-day horizon the same grading is weak, which is why the test saw little. The slope on width was t 1.16 over all days and t 0.94 on down days. The widest quarter of down days gained +1.69 % (t 1.04, 15 cases) and the narrowest lost -2.75 % (t -1.28, 21 cases).
- **F4:** At 7 and 10 days the grading is gone. The 7-day slope on width was t -0.15 (63 cases) and t -0.58 on down days (32 cases). The effect is a 5-day move that the 3-day test caught only partly and that longer holds give back.
- **F5:** On down days the size of the fall against the coin's 20-day swing grades the next 5 days as width does. The slope on the fall's size was t 2.25 (53 cases), with t 1.08 at 3 days. The largest third of falls gained +4.58 % at 3 days (t 1.45, 21 cases) and +1.33 % at 5 days (t 1.33, 19 cases). The smallest third lost -3.06 % at 3 days (t -2.10, 30 cases) and -5.68 % at 5 days (t -2.49, 12 cases).
- **F6:** The day's own direction does not order the next days in choppy calm, as the brief says. The Spearman correlation of the day's return with the next excess return was -0.04, 0.01 and -0.06 at 1, 3 and 5 days. The 5-day excess was -1.55 % after down days and -0.21 % after up days.
- **F7:** The 5-day width grading points the same way on 4 of the 5 coins, with Spearman correlations of BCH 0.35, ETH 0.44, XMR 0.25, XRP 0.15 and ZEC -0.05. Its level is unstable across years: the mean 5-day excess was +3.77 % in 2020 (t 2.62, 29 cases) and -2.57 % in 2021 (t -2.34, 44 cases).

## Ideas
- `103-02.g1.d2.c1_wide-down-day-five-day-lift` (from F2, F3, F4, F7): In a choppy, calm market, a day that closed down with a high-to-low range wider than the coin's average daily range of the past 20 days is followed by a rise over the next 5 days, the larger the wider that down day was against its 20-day average range.
- `103-02.g1.d2.c2_outsized-fall-five-day-rebound` (from F5, F2, F6): In a choppy, calm market, a day that closed down is followed by a rise over the next 5 days, the larger the further that day fell against the coin's typical daily move of the past 20 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
