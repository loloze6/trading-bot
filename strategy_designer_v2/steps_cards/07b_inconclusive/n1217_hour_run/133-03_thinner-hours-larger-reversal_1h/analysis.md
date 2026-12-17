---
line: 7.b inconclusive
backtest: 133-03_thinner-hours-larger-reversal_1h
idea tested: 133-03_thinner-hours-larger-reversal
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3698 USD
---
## Findings
- **F1:** Step 5's main slope is on the idea's side (t 4.63, 86,143 grid cases), but at the plan's 8-hour horizon quietness adds nothing beyond move size: the raw value's coefficient has t -0.90 in step 5 and t -0.33 in the explore half (24,877 cases), while the plain reversal has t 1.82. The 8-hour quietness quartiles are not ordered either: slopes are 6.9, 7.7, 20.4 and 3.6 bp, with the quietest at t 1.04.
- **F2:** Over the next 4 hours quietness does add beyond move size: the raw value's coefficient has t 4.96 against the plain reversal's t -1.80 (49,872 cases). The 4-hour slope rises steadily from the busiest to the quietest quartile (3.8, 6.9, 11.4, 16.8 bp; t 2.6 to 9.4). The extra effect fades with horizon: raw t is 2.92 at 6 hours, -0.33 at 8 and 0.65 at 12.
- **F3:** The reversal comes only after falls. At 8 hours the slope is 24.8 bp with t 7.63 after falls (12,238 cases) and -1.4 bp with t -0.48 after rises (12,715 cases).
- **F4:** At 4 hours after falls, the reversal grows with quietness inside each coin's quartiles: 13.2, 14.3, 34.9 and 50.3 bp (t 4.4 to 15.2), and quietness beats move size there (raw t 5.94, plain t 0.19, 24,802 cases). After rises the quartiles show nothing ordered (-7.0, -3.2, 4.0, 1.8 bp), and raw t is 0.76.
- **F5:** The 4-hour quietness effect is not one coin or one period. Raw t is positive for 9 of 10 coins and reaches at least 2 on LTC, XMR, DOGE, CRV and FIL. It holds in both halves of the windows (t 1.84 in w1–w12, 4.56 in w13–w18) and in choppy (2.91) and rising (4.33) trends, so no single regime carries it.
- **F6:** The pooled effect is too small to pay for a trade. The unusual move is +0.07 % per 8-hour case, 0.023 of a usual move, against a cost of 0.31 %, which is 0.2 times the cost. At 8 hours only the largest fifth of moves reverses clearly (+0.34 %, t 4.46), while the bottom two fifths do not (-0.02 % and -0.01 %).

## Ideas
- `133-03.b1_thin-hour-falls-rebound` (from F2, F3, F4, F5, F6): A coin's fall over the past four hours is followed by a rise over the next four hours. That rise is larger the lower the coin's habitual volume in those four hours is compared with its habitual volume across the whole day, for a fall of a given size.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
