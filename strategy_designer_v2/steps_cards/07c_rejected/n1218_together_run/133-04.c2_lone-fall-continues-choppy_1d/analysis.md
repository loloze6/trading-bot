---
line: 7.c no effect
backtest: 133-04.c2_lone-fall-continues-choppy_1d
idea tested: 133-04.c2_lone-fall-continues-choppy
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4651 USD
---
## Findings
- **F1:** The tested lone-fall short earned nothing. Step 5 measured an unusual 3-day move of -0.26 % per case, signed short (t -0.54, 320 case-days, 399 cases, strength -0.032), and the larger-forecast half did worse than the smaller half by 1.88 %. The book lost money (Sharpe -0.76, Calmar -0.165), and the total move of -0.66 % is -2.0 times the 0.33 % cost of a trade.
- **F2:** Much of the test's breadth signal was read from too few other coins. Graded by how many other coins had a 3-day return, the choppy short bars (3-day grid) gave +0.75 % signed short with 1-2 others (t_day 0.63, 21 cases), +1.28 % with 3-5 others (t_day 0.80, 18 cases) and +4.77 % with 6-11 others (t_day 2.40, 22 cases, 14 days). The effect only shows where "lone" is measured on a real cross-section, and those cases are few.
- **F3:** The lone fall's continuation is not graded the way the idea says. On the 3-day grid with at least 3 other coins, choppy lone falls moved -3.03 % beyond drift over 3 days (t_day -2.24, 41 cases, 28 days), against -1.04 % for all choppy bars. But the follow-on fall is about the same for deep, mid and shallow falls (-3.59 %, -2.62 %, -3.56 %). Its rank correlation with the down share of the other coins is -0.14: a broader fall was followed by more falling, the opposite of the idea's grading.
- **F4:** In a choppy market, a coin's 3-day rise shared by most other coins is given back. Beyond the coin's drift it moved -1.18 % over the next day (t_day -2.65, 394 cases, 176 days), -1.99 % over 3 days (t_day -1.83, 128 cases, 58 days) and -4.29 % over 5 days (t_day -2.05, 85 cases, 34 days). The choppy baseline over 5 days was -2.03 %.
- **F5:** The broad-rise give-back belongs to the choppy trend only. Over 3 days, broad rises moved -1.99 % in choppy, +0.01 % in falling (119 cases) and +2.43 % in rising (163 cases). Within choppy it holds in both years (-1.71 % in 2020, -2.13 % in 2021) and on most coins: BCH -3.55 % (t -2.47), XMR -3.10 % (t -2.82), DOGE -3.01 %, LTC -1.49 %.
- **F6:** Its grading by breadth is weak. Among choppy 3-day rises, the tertiles by share of other coins up gave -1.28 % (fewest up), -3.00 % (middle) and -2.47 % (most up). The rank correlation of the next 3-day move with the up share is -0.11 (152 cases). Lone choppy rises also fell (-3.58 % over 3 days, t_day -1.71, 24 cases), so part of the give-back belongs to choppy rises in general.

## Ideas
- `133-04.c2.c1_choppy-broad-rise-reverts` (from F4, F5, F6): When a coin has risen over the last 3 days together with most of the other coins of the run, it gives back part of that rise over the next 5 days, only while the market is choppy. The give-back is larger the larger the share of other coins that rose with it.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
