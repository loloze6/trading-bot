---
line: 7.a not observable
backtest: 133-03.a1_yield-rise-catch-up-all-coins_1d
idea tested: 133-03.a1_yield-rise-catch-up-all-coins
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 1
cost: 0.3351 USD
---
## Findings
- **F1:** Over the explore half (windows w2 to w18, years 2016 to 2021), the 2-year yield's 20-day change never reached the plan's 0.46 points on any of 9,504 coin-bars across 10 coins: 0 situation bars, 0 short-forecast bars and 0 short grid cells out of 464 grid cells, at every one of the 20 possible grid offsets.
- **F2:** In those years the yield's 20-day change has a standard deviation of 0.137 points, a 95th percentile of 0.17 and a 99th percentile of 0.217, so the plan's 0.46 sits at about 3.4 standard deviations, not about 2 as its fidelity states; the situation exists only in the check half's fastest rate-rise episodes.
- **F3:** Across all four folds and 19 coins, step 5 found only 6 cases on 2 distinct case days, against the plan's minimum of 20 case days; its t of 18.4 rests on those 2 days and cannot be read.
- **F4:** The situation is set by one market-wide series (the 2-year yield) that is the same for every coin, and the grid starts on the same days for coins sharing a window, so adding coins adds cases on the same days, not new case days. Step 5 already used all 19 coins and got 2 days, so more coins cannot reach 20.
- **F5:** The idea's times are in days and its horizon is 20 days, so on 4h, 2h or 1h bars the grid still has one cell per 20 days of a window and the yield still changes once a day; another bar size gives the same case days. The hourly bars also end at the end of 2025, so they cover fewer periods than the daily ones.

## Ideas
- No ideas: The plan needs at least 20 distinct case days, but its situation (a 20-day rise of the 2-year yield of 0.46 points or more) occurred on 0 days in 2016 to 2021 and gave only 2 case days over all folds A to D and all 19 coins. No coins, periods or bar sizes available could give more than those 2 days, since the case days are set by the yield alone and the folds already cover every year of data.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
