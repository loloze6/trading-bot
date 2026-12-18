---
line: 7.g patterns
backtest: 133-01.c1_coins-follow-broad-common-moves_1d
idea tested: 133-01.c1_coins-follow-broad-common-moves
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4271 USD
---
## Findings
- **F1:** Across the 5-bar grid cases, the market's standardised 3-day move does not grade the coin's next-5-day excess return. By quintile of the market z the excess is -1.23 %, -1.63 %, +1.93 %, +0.83 % and +2.54 %, with t between -2.5 and +2.0 on about 360 cases each. That is not monotone, and it matches step 5's slope t of -0.47 on 6021 cases.
- **F2:** The brief's laggard mechanism points the wrong way. On broad 3-day moves, coins that lagged the market most continued least in the market's direction: +1.29 % over 5 days against +4.76 % for the coins that led most (106 cases per quartile). Their 5-day return relative to the market was +0.95 % against +2.56 %.
- **F3:** Breadth does not grade the follow-through. The mean signed 5-day excess by breadth band is +3.01 %, +0.33 %, +0.26 %, +4.20 % and +0.04 % from narrowest to broadest. The breadth-weighted slope has t 1.23 (1067 cases, only 122 distinct days).
- **F4:** The coin's own 3-day move continues only weakly by trend regime: slope t 1.32 in rising, 0.52 in falling and -0.50 in choppy, on 880, 675 and 513 cases. The day-summed signed t of 2.39 in rising does not hold up in the slope.
- **F5:** The strongest regime cell, falling calm, is not stable across windows. Own 3-day continuation there has slope t 2.14 (339 cases, 123 days) and market-move slope t 2.51 (301 cases). The own-move slope splits into t 0.78 in w1–w9 against 2.89 in w10–w18, and this cell was one of about 20 regime-by-measure cells read.
- **F6:** Weekday, coin 1-day return and 20-day volatility quintiles show no graded pattern. The largest weekday excess is -1.92 % (Thursday, 313 cases), the volatility quintiles range from -0.10 % to +0.80 % with every t under 1.2, and the 1-day return quintiles are not monotone.
- **F7:** The book's daily return correlates only 0.15 with the coin's. Its Sharpe of 0.11 is below holding by 0.76, and at 0.32 % per trade the cost is about ten times the idea's total move per case of +0.04 %.

## Ideas
- No ideas: I read the market move, breadth, laggard gap, own 3- and 1-day moves, volatility, weekday and every regime cell, and no pattern stood out beyond what that many angles would produce by chance. The best cell, falling calm continuation, is about t 2, carried by one half of the windows, and near what the map's falling calm short books already hold.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
