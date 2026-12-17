---
line: 7.c no effect
backtest: 133-06.c1_deep-low-funding-rebounds_1d
idea tested: 133-06.c1_deep-low-funding-rebounds
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4069 USD
---
## Findings
- **F1:** The tested idea does not show at any horizon. Funding far below its 90-day mean (gap z ≥ 2) gives an excess return of +1.95 % at 3 days (t 1.02, 39 cases), -0.23 % at 5 days (t -0.07, 22 cases) and +6.7 % at 10 days (t 1.31, 13 cases). The gap's rank correlation with the excess return is 0.008 at 3 days (p 0.81) and -0.086 at 5 days (p 0.05), so the effect is not graded either.
- **F2:** In a choppy market the brief's mirror case appears: funding far above its 90-day mean (gap z ≤ -2) is followed by a fall. The excess return is -4.2 % over 3 days (26 cases on 18 days, t by day -1.40, 38 % up), -2.8 % over 5 days (19 cases on 11 days, t by day -2.71) and -7.7 % over 10 days (8 cases, t -3.26, 25 % up).
- **F3:** The choppy fall after high funding is ordered by the gap's size. Over 3 days in choppy markets the excess return is -4.2 % for z ≤ -2, -0.65 % for z between -2 and -1, and -1.0 % for z between -1 and 0, against +0.5 % for z between 0 and 1.
- **F4:** The choppy fall after high funding is spread across coins and two of three windows, not carried by one. Over 3 days it is negative on 5 of 7 coins (XRP -9.6 %, t -2.76; ALGO -6.8 %; XMR -6.7 %; BCH -4.7 %), in w17 (-7.0 %, 14 cases) and in w18 (-4.2 %, t by day -2.61), and positive only in w15 (+2.3 %, 6 cases). In calm choppy markets it is -5.0 % (t by day -2.58).
- **F5:** Outside choppy markets, high funding is followed by the opposite move. In falling markets, funding far above its mean is followed by an excess of +4.7 % over 5 days (14 cases, t 2.25, 71 % up). When the coin had already risen more than 10 % over 7 days, high funding (z ≤ -1) is followed by +7.9 % over 5 days (31 cases, t by day 1.77). So the crowding unwind is confined to choppy markets.
- **F6:** The tested idea's down-day condition is not supported. After funding far below its mean, a down day is followed by +4.0 % over 3 days (20 cases, t 1.28) against -0.2 % after an up day (19 cases). Among cases with z ≥ 1, however, days falling more than 5 % give -0.4 % over 3 days (17 cases) and days falling 2 to 5 % give -4.2 % (t by day -2.11). The larger the fall, the larger the rise does not hold.
- **F7:** The idea is too small to pay for its trades. Its unusual move is +0.23 % per case (t 0.42), which is 0.7 times the 0.33 % cost of a trade. The book's Sharpe is 0.21, against 0.33 less than holding the coins.

## Ideas
- `133-06.c1.c1_choppy-crowded-longs-unwind` (from F2, F3, F4, F5): In a choppy market, when a coin's funding sits far above its own 90-day average, measured in the gap's own 90-day standard deviations, the coin falls over the next 5 days more than it usually does; the larger the gap, the larger the fall.
- `133-06.c1.c2_calm-choppy-funding-fade` (from F2, F3, F4): In a choppy calm market, when a coin's funding sits far above its own 90-day average, measured in the gap's own 90-day standard deviations, the coin falls over the next 3 days more than it usually does; the larger the gap, the larger the fall.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
