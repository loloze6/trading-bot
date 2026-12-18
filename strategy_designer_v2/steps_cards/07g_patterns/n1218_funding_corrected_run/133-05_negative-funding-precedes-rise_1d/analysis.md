---
line: 7.g patterns
backtest: 133-05_negative-funding-precedes-rise_1d
idea tested: 133-05_negative-funding-precedes-rise
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4438 USD
---
## Findings
- **F1:** How far funding sits from its own 60-day level, in either direction, is followed by a higher 5-day excess return, while its signed value predicts nothing. On 752 non-overlapping 5-day cases, the excess return correlates with |funding z| at r 0.134 (p 0.0002) and with signed funding z at only r 0.039 (p 0.29). In a regression that also holds the last day's move, |funding z| keeps a slope of +0.165 usual moves with t 3.38 (not clustered by day). By funding z quintile, the excess return is +0.17 usual moves (t 2.20) in the lowest quintile, +0.24 (t 2.58) in the highest, and between -0.09 and +0.02 in the middle three.
- **F2:** Funding below its own usual level is followed by a rise in 4 of the 5 windows. In the lowest 20 % of funding z, the 5-day excess return is +7.3 % in w14 (t by day 1.77), +4.9 % in w15 (t 2.41), +8.6 % in w16 (t 2.69) and +3.9 % in w17 (t 2.06). Only w18 is negative, at -3.2 % (t -0.64).
- **F3:** Funding above its own usual level is also followed by a rise, which runs against the brief, but this is not reliable once cases of one day are taken together. In the top two deciles the excess return is +7.3 % (t by day 1.33) and +2.5 % (t 0.87). Across windows it is carried by w16, at +14.2 % over 8 days, and near zero in w14, w17 and w18. These cases follow rises: the past 20-day return is +25 % to +37 % in those deciles.
- **F4:** The tested signal, funding below zero, is rare. Only 50 of 752 grid cases have negative funding (excess +0.16 usual moves, t 1.57). The idea's size is an unusual move of -0.08 % per case (t -0.19), against a trade cost of 0.32 %. The book earned -0.7 to +10.8 bps a day per window, while holding earned -3.2 to +206.6 bps a day, so its Sharpe minus holding's is -0.44.
- **F5:** A large last-day move in either direction, against the coin's 20-day volatility, is followed by a 5-day rise above the coin's drift.
- **F6:** The signed last-day move and the past 5-day return show no graded pattern. The signed last-day move's slope is -0.008 (t -0.22) once its size is held. The past 5-day return's quintiles run non-monotonically: +0.08, -0.23 (t -3.64), +0.02, +0.05, +0.02. Weekday next-day returns follow the coins' drift, positive Tuesday to Saturday, and are not a separate effect.

## Ideas
- `133-05.g1_funding-below-own-norm-rises` (from F2, F1, F4): The further a coin's daily funding rate falls below its own average of the last 60 days, measured against its usual swing over that time, the more the coin's price rises over the next 5 days.
- `133-05.g2_extreme-funding-either-way-rises` (from F1, F3): The further a coin's daily funding rate departs from its own average of the last 60 days in either direction, measured against its usual swing over that time, the more the coin's price rises over the next 5 days.
- `133-05.g3_outsized-day-then-rise` (from F5, F6): The larger a coin's last daily move in either direction compared with its daily moves over the last 20 days, the more the coin's price rises over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
