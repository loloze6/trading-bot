---
line: 7.c no effect
backtest: 133-01_quiet-hour-rise-reverses_1h
idea tested: 133-01_quiet-hour-rise-reverses
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3822 USD
---
## Findings
- **F1:** The tested short side has no effect. Step 5 measured an unusual 8-hour move of -0.03 % per case in the short direction (t -0.99, 34,709 cases on 3,536 days). In my own sample of one quiet-to-busy transition per coin-day (8,564 cases), the top quintile of quiet-hour return moved -0.03 % against drift over the next 8 hours (t -0.26) and -0.12 % over 4 hours (t -1.40), so quiet-hour rises are left roughly unchanged rather than given back.
- **F2:** The market reverses quiet-hour falls instead of rises. The bottom quintile of quiet-hour return (the largest quiet-hour falls) rose above drift by +0.27 % over the next 4 busy hours (t 3.37), +0.25 % over 8 hours (t 2.36) and +0.56 % over 24 hours (t 3.00).
- **F3:** The reversal is graded on the fall side. On quiet-hour falls only (4,250 cases), the following move against drift fell by -63 bps per standard deviation of quiet-hour return at 4 hours (t -11.1), -48 bps at 8 hours (t -6.1) and -102 bps at 24 hours (t -4.4). On rises only (4,314 cases) the slope was weaker: -18 bps at 4 hours (t -3.3), -7 bps at 8 hours (t -0.9) and -13 bps at 24 hours (t -0.9).
- **F4:** Quiet hours are special only at a short horizon. At 4 hours the slope on quiet-hour return (-27 bps per standard deviation, t -9.1) is about three times the slope on busy-hour return (-9.5 bps, t -3.1). At 8 hours the two are alike (-20 bps, t -4.7, against -17 bps, t -4.1), so the plan's 8-hour horizon blurs the part that belongs to the quiet hours.
- **F5:** The quiet-hour reversal is not on one coin or in one regime. The slope is negative for 8 of 10 coins (DOGE -126 bps t -5.8, ATOM -59 bps t -4.3, LTC -22 bps t -2.7; XRP is the exception at +23 bps t 2.2) and in 5 of 6 years (2017 +19 bps t 1.3 is the exception). By trend it is strongest in choppy markets (-40 bps, t -5.1), then rising (-24 bps, t -3.3), and absent in falling ones (-6 bps, t -0.7).
- **F6:** Some caveats on these numbers.

## Ideas
- `133-01.c1_quiet-hour-fall-rebounds` (from F2, F3, F4, F5, F6): When a coin has fallen during its habitually quietest hours of the day (the hours where its own volume is usually lowest), its price rises back over the next four busy hours. The larger the quiet-hour fall, the larger the rise.
- `133-01.c2_quiet-hour-move-fades-early` (from F3, F4, F5): When a coin has moved during its habitually quietest hours of the day (the hours where its own volume is usually lowest), its price moves back the other way over the next four busy hours. The larger the quiet-hour move, the larger the move back.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
