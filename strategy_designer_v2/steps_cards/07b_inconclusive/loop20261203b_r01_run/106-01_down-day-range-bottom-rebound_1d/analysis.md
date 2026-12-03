---
line: 7.b inconclusive
backtest: 106-01_down-day-range-bottom-rebound_1d
idea tested: 106-01_down-day-range-bottom-rebound
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4134 USD
---
## Findings
- **F1:** The test's result is on the predicted side but weak: the slope t is +1.00 on 215 cases and 151 days, and the unusual move is +0.21 % per case (t 0.38, 0.032 of a usual move). In the explore half, recomputed with day-clustered errors, grading on the close's place in the 20-day range is near zero at every horizon on down days in choppy agitated: t +0.67 over 1 day (316 cases, 223 days), -0.02 over 2 days (152 cases), +0.39 over 3 days (94 cases, 72 days).
- **F2:** The range-position grading is not monotone. Over 3 days, the excess return on down days by range fifth, from the floor up, is +0.89 %, -1.21 %, +2.43 %, +1.48 % and -2.76 % (29, 24, 17, 13 and 11 cases). Over 2 days, the lowest quarter gives +1.58 % but the next quarter gives -0.85 %.
- **F3:** The size of the down day grades the rebound better than the range position does. On down days in choppy agitated, the slope of the excess return on the size of the fall has a clustered t of +2.12 over 3 days (94 cases, 72 days) and +1.98 over 1 day (316 cases, 223 days). The next day's excess is +1.53 % and +1.64 % after the two largest-fall quartiles, against +0.34 % and +0.72 % after the two smallest.
- **F4:** Down days in choppy agitated are followed by a positive next-day excess of +1.06 % (clustered t 2.08, 223 days). Over 3 days the same mean is only +0.29 % (t 0.24), so most of the rebound comes in the first day.
- **F5:** The down-versus-up contrast the brief predicts is absent. Over 3 days the range grading after up days (t +0.23, 131 cases) is about the same as after down days (t +0.39, 94 cases).
- **F6:** The weak 3-day range grading is split by coin. LTC (t 1.89, 32 cases) and XMR (t 1.88, 10 cases) are positive, while BTC (-0.14, 14 cases) and ZEC (-0.59, 22 cases) are not. Only 7 of the 12 planned coins ran in the explore half, and 6 coins with data in folds A and D (AVAX, SOL, NEAR, LINK, TRX, UNI) plus SUI, TAO and ONDO in fold D were not in the test.

## Ideas
- `106-01.b1_range-floor-rebound-more-coins` (from F1, F6): In a choppy, agitated market, on a down day, the lower the close sits within the coin's 20-day high-to-low range, the larger the rise over the next 3 days.
- `106-01.b2_deep-down-day-rebound` (from F3, F4, F2): In a choppy, agitated market, on a down day, the larger the day's fall, the larger the rise over the next 3 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
