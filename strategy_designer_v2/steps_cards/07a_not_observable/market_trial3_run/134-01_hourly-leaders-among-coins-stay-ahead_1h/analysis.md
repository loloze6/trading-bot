---
line: 7.a not observable
backtest: 134-01_hourly-leaders-among-coins-stay-ahead_1h
idea tested: 134-01_hourly-leaders-among-coins-stay-ahead
step 5: not observable
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.6811 USD
---
## Findings
- **F1:** The plan's situation almost never occurs. The 24-hour mean of the hourly place, minus 0.5, reached ±0.3 on 0.0007 % of bars. Its largest absolute value was 0.303, against a typical spread (std) of 0.055. On the 6-hour grid that gave 1 case on 1 day, against the plan's minimum of 100 cases on 30 days; the regime detector put only 2 of 283,185 bars in "trending".
- **F2:** The rarity comes from how places behave hour to hour. The hourly place swings widely (std 0.322, with 0 and 1 the two most common values, 33,097 and 32,152 bars). But it reverses from one hour to the next (mean lag-1 autocorrelation −0.134, lag-6 −0.001). So its 24-hour mean has a smaller spread (0.055) than independent hours would give (0.066). Sitting in the top or bottom fifth of places for a whole day is about 5.5 standard deviations out.
- **F3:** The situation does not become reachable in any year or with more coins. The largest absolute 24-hour mean was 0.29 in 2016, 0.25 to 0.26 in 2017 to 2019, 0.30 in 2020 and 0.28 in 2021. In that time the market went from about 3 coins (2016) to about 16 (2021), and the count at ±0.3 stayed at 0 every year except 2 bars in 2020.
- **F4:** Even loosened levels are thin. On the grid, ±0.2 gives 90 cases on 65 days and ±0.15 gives 540 cases on 324 days. The plan's level ±0.3 sits far beyond them, so adding coins or periods cannot scale 1 case up to 100. The explore half already holds 10 coins and 18 windows. The full available data (19 coins, hourly bars only through 2025, about twice these coin-hours at most) would give on the order of 2 to 5 cases.
- **F5:** The 2 cases that did occur are too few to read. Their size is a mean unusual move of −3.93 % over 6 hours (t −1.26, on 2 days). The book took essentially no positions: 0 % of days in a position and 0.000124 trades per day.

## Ideas
- No ideas: The plan needs at least 100 cases on 30 days, but at the stated level (a 24-hour mean place in the top or bottom fifth, measured hour by hour) the available hourly data gave 1 case on 10 coins and 18 windows and could give only about 2 to 5 on all 19 coins and all folds, because the hourly place reverses each hour and its daily mean never strays that far. Any other bar size would no longer measure the place hour by hour, so it would be a different idea.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
