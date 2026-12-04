---
line: 7.c no effect
backtest: 109-01_chop-closing-range-position-rises_1d
idea tested: 109-01_chop-closing-range-position-rises
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4116 USD
---
## Findings
- **F1:** In choppy agitated bars, where the close sits in its 30-day closing range (from -1 at the low to +1 at the high) has a positive slope on the 5-day excess return that cannot be told from zero: t 0.99 on the plan's grid (102 cases, 67 days, slope +0.031), and t 1.26 to 1.79 on the four shifted grids. Over 3 days it is t 1.21 to 1.34, over 10 days t 0.70. This matches the verdict's t 0.74.
- **F2:** The effect shows as a split at the middle of the range, not as a rise that grows toward the top. On the plan's grid, closes in the upper half earn a mean 5-day excess of +4.66 % (median +2.11 %, 50 cases) and closes in the lower half earn -3.23 % (52 cases), Welch t 2.66.
- **F3:** Inside the upper half the slope is negative (-0.147, t -1.22, 50 cases, 38 days). By band of range position the mean excess is +12.4 % at (0, 0.5], +0.8 % at (0.5, 0.9] and +2.0 % at (0.9, 1] (15 to 19 cases each). The plan's forecast is zero in the lower half and graded only within the upper half, so it bet on the one part where no grading exists.
- **F4:** The coin's 30-day return divided by its own 30-day swing ranks the next 5 days at least as well as range position. Its slope t is 1.32 to 1.91 across the five grids (1.76 over 3 days). By tercile the mean 5-day excess is -2.6 % for the lowest, +0.6 % for the middle and +3.9 % for the highest (34 cases each). This goes against the brief's claim that the gain over the past weeks does not matter.
- **F5:** Distance from the 30-day closing high, measured in the coin's own 30-day swings, is weaker but has the same sign: slope t 0.96 to 1.47 over 5 days and 1.05 to 1.20 over 3 days.
- **F6:** How the range position moved over the last 5 days adds nothing. Its slope t runs from -1.25 to +0.56. In the upper half, coins that rose in the range earn +6.0 % and coins that fell in it earn +5.0 %.
- **F7:** The weak positive slope is not specific to choppy agitated markets. Over 5 days it is t 1.84 in choppy calm, 1.87 in rising calm and 2.11 in rising with unknown agitation, and t 0.00 in falling agitated.
- **F8:** Within choppy agitated it is thin and uneven. By coin, LTC has t 1.24 (35 cases) and ZEC t 0.14 (27 cases). By year, 2020 has t 0.94 and 2021 t 0.16.
- **F9:** Cost does not explain the missing effect. The measured total move per case was +3.01 % against a 0.30 % round-trip cost, and the book's Sharpe of 0.82 still trailed holding by 0.31.

## Ideas
- `109-01.c1_chop-swing-scaled-month-gain` (from F4, F2, F9): In a choppy, agitated market, the larger a coin's return over the past 30 days relative to its own daily swings over those 30 days, the more the coin rises over the next 5 days.
- `109-01.c2_chop-swing-scaled-month-high-distance` (from F5, F2, F1): In a choppy, agitated market, the smaller the distance between a coin's close and its highest close of the past 30 days, measured in the coin's own swings over those 30 days, the more the coin rises over the next 5 days.
- `109-01.c3_chop-range-position-three-days` (from F1, F2, F3): In a choppy, agitated market, the higher a coin's close sits within its range of closes over the past 30 days, from its lowest close to its highest, the more the coin rises over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
