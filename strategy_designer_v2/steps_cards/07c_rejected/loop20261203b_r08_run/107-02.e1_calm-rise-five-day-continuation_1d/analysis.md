---
line: 7.c no effect
backtest: 107-02.e1_calm-rise-five-day-continuation_1d
idea tested: 107-02.e1_calm-rise-five-day-continuation
step 5: no effect
step 6: profitable enough
mode: one call
explorations: 3
cost: 0.7516 USD
---
## Findings
- **F1:** The verdict's single grid hides a positive graded relation, because the slope depends on which day the 10-day grid starts. On the explore half, the t of the 10-day excess return on the 5-day rise ranges from -0.01 to 4.33 across the ten grid offsets (23 to 33 cases each), and nine of ten are positive. On the recorded forecast it ranges from 0.24 to 2.91, all positive.
- **F2:** Pooled over every rising-calm bar (280 bars, 24 ten-day clusters), the 10-day excess return rises with the 5-day rise: clustered t 1.92 on the raw rise, 1.98 on the rise scaled by the coin's 60-day swing, and 1.84 on the forecast. That is about two standard errors, not more.
- **F3:** The effect is graded across the whole range of the 5-day rise. The quintiles of the 5-day rise (about 98 overlapping cases each) are followed by 10-day excess returns of -7.7 %, -1.3 %, -1.9 %, +1.0 % and +9.3 %. Bars with a 5-day fall average -4.3 % (223 cases), and bars with a 5-day rise average +3.4 % (265 cases).
- **F4:** On the long side only, the move comes from the strongest rises scaled by the coin's swing. Bars with a positive 5-day rise (150 bars, 20 clusters) have a clustered t of 2.05 on that scaled rise. Their terciles give -5.4 %, +4.1 % and +16.2 % over 10 days. The weakest third loses, which is where the size's negative unusual move (-1.97 %, t -1.83) and its negative total move (-0.54 %, -1.7 times the 0.31 % cost of a trade) come from.
- **F5:** Scaling the rise by the coin's swing makes the relation clearer than the raw rise in most grids. At grid offset 0 the t is 5.10 against 4.33 for the raw rise, and the scaled t is larger in all ten offsets.
- **F6:** The steadiness the brief is about adds nothing once the size of the rise is held equal, which is the brief's own third way of being wrong. Over 10 days, the share of up days over 20 days alone has a clustered t of 0.74. Alongside the swing-scaled 20-day rise it has t -1.31, while the 20-day rise keeps t +2.30. Over 5 days the pattern is the same: t -0.97 for the share and +1.98 for the rise.
- **F7:** The effect is uneven by coin and by year, so it is not yet sure. XRP carries the most: its top quintile of the scaled rise is followed by +69 %, and leaving XRP out lowers the offset-0 t from about 4.3 to 2.46. ETH (150 of 280 bars) is positive only in its top quintile (+8.2 %). LTC is negative in every quintile. The correlation with the 5-day rise is 0.29 in 2020 (230 cases) and 0.14 in 2021 (152 cases).

## Ideas
- `107-02.e1.c1_swing-scaled-five-day-continuation` (from F1, F2, F3, F4, F5): In a rising, calm market, the larger a coin's rise over the last 5 days measured against its usual daily swing, the more it rises over the next 10 days.
- `107-02.e1.c2_swing-scaled-twenty-day-continuation` (from F2, F6, F7): In a rising, calm market, the larger a coin's rise over the last 20 days measured against its usual daily swing, the more it rises over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
