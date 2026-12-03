---
line: 7.g patterns
backtest: 106-01.b1_range-floor-rebound-more-coins_1d
idea tested: 106-01.b1_range-floor-rebound-more-coins
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4162 USD
---
## Findings
- **F1:** In choppy agitated bars, on down days, the coin's 3-day return beyond its normal drift falls as the day's own return rises, so the larger the fall the larger the rebound. The day-clustered slope on the 1-day return is -0.318 (t -3.41, 107 cases) on the plan's grid. It is -0.728 (t -1.99, 141 cases) and -0.295 (t -2.37, 104 cases) on the two shifted grids.
- **F2:** The tested grading by the close's place in the 20-day range does not show. On down days its slope is -0.016 (t -0.41, 94 cases), and the 3-day excess by tercile of range position is +1.62 %, -1.23 % and +1.17 %, from the floor upwards. Regressed together with the day's return, its coefficient is +0.002 against -0.329 for the day's return.
- **F3:** The day-size grading on down days points the same way on every coin and in every window with enough cases.
- **F4:** Measured against the coin's recent swing, the largest down days carry most of the rebound. Pooling the three grids (308 cases), the 3-day excess return is +5.75 % (62 cases) in the quintile with the largest fall over the 20-day standard deviation, against +1.25 %, +0.22 %, -1.15 % and +0.68 % in the other quintiles. The slope's t is -1.12, -1.89 and -1.94 on the three grids.
- **F5:** The grading is partly carried by a few extreme days. With the largest 5 % of falls clipped, the plan-grid t drops from -3.41 to -2.02. On ranks it is -1.40, -1.46 and -1.77 on the three grids. On the plan grid, the 3-day excess by quartile of the day's return, from largest fall to smallest, is +1.76 %, +2.32 %, +0.95 % and -1.32 %.
- **F6:** The rebound size clears the cost on the deepest falls. In choppy agitated bars the mean 3-day excess is +1.02 % (t 1.39, 252 cases), against -0.11 % outside the regime. In the top fall-size quintile it is +5.75 %, about 21 times the 0.27 % cost of a trade. The tested range-floor book's unusual move was 0.8 times that cost.

## Ideas
- `106-01.b1.g1_swing-scaled-down-day-rebound` (from F1, F4, F5, F6): In a choppy, agitated market, the larger a coin's fall on a down day, measured against its usual daily swing over the past 20 days, the larger its rise over the next 3 days.
- `106-01.b1.g2_down-day-size-rebound` (from F1, F2, F3, F5): In a choppy, agitated market, on a down day, the larger the coin's one-day percentage fall, the larger its rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
