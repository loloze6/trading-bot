---
line: 7.g patterns
backtest: 103-01.g1.b2_range-multiple-three-day-lift_1d
idea tested: 103-01.g1.b2_range-multiple-three-day-lift
step 5: confirmed
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4125 USD
---
## Findings
- **F1:** In choppy calm markets the day's range multiple (range over its 20-day mean range) predicts the coin's excess return over holding more strongly at 5 days than at 3: the day-clustered slope t is 2.13 at 5 days (88 cases, slope 0.035) against 1.61 at 3 days (146 cases), 1.71 at 1 day (451 cases) and 0.64 at 10 days (46 cases).
- **F2:** At 5 days the move across range-multiple quintiles in choppy calm is larger than the backtest's cost of a trade. Mean excess is -3.7 % and -4.6 % in the two narrowest quintiles (t -1.78 and -1.94), -0.0 % in the middle quintile, and +2.2 % and +0.9 % in the two widest. The total move is +3.8 % and +2.2 % in the two widest quintiles, against a cost of 0.35 % per trade. At 3 days the widest quintiles total only +2.7 % and +0.8 %.
- **F3:** The effect is specific to choppy calm. Over all regimes the same range-multiple slope t is only 1.12 at 3 days (1,182 cases) and 0.84 at 5 days (714 cases).
- **F4:** The day's direction does not carry the effect, as the brief says. At 3 days, wide days that closed down give +0.96 % excess and wide days that closed up give +0.21 %. Narrow days give -2.3 % (down) and -1.6 % (up). The close-location slope is t 0.38 at 3 days and 1.82 at 5 days, neither beyond 2.
- **F5:** Other angles show nothing beyond chance given how many were looked at: relative volume, prior 10-day return, weekday and close location, each alone and crossed with range tercile. The largest cells reach |t| of about 2.1 to 2.6 on 3 to 35 cases among more than 50 cells, for example a low close followed by -3.0 % excess over 5 days, t -2.34, 35 cases. The prior 10-day return slope is t -0.24 at 3 days and 0.46 at 5 days.
- **F6:** The book's gain is narrow and uneven:

## Ideas
- `103-01.g1.b2.g1_range-multiple-five-day-lift` (from F1, F2, F3, F4): In a choppy, calm market, the larger a day's high-to-low range as a multiple of the coin's average daily range of the past 20 days, the larger the coin's rise over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
