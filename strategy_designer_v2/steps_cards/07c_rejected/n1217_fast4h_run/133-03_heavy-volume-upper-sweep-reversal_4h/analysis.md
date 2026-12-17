---
line: 7.c no effect
backtest: 133-03_heavy-volume-upper-sweep-reversal_4h
idea tested: 133-03_heavy-volume-upper-sweep-reversal
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4431 USD
---
## Findings
- **F1:** Over the plan's 3 bars, a bar that pushes above the prior 24-hour high and closes back below it is followed by no move back down: the excess fall is -4.3 bp (t -0.49, 4,903 non-overlapping cases); at 6 bars it is +18.4 bp (t 1.21) and at 12 bars +23.6 bp (t 0.98), all within noise.
- **F2:** Heavier volume on the upper sweep is followed by a rise, not a deeper fall, which is the opposite of the idea. Over 3 bars the top volume tercile shows a fall of -29.2 bp against the drift (t -2.07), meaning the price went up; the lowest tercile shows a fall of +15.4 bp (t 1.19). The slope of the excess rise on log volume ratio is +12.2 bp at 3 bars (t 1.40) and +28.6 bp at 6 bars (t 2.12, 3,929 cases).
- **F3:** The mirror sweep, a push below the prior 24-hour low with a close back above it, is followed by a further fall, not a rebound. The excess rise is -15.1 bp over 1 bar (t -2.45, 5,657 cases) and -26.2 bp over 3 bars (t -2.40, 4,665 cases). The deeper the push below the low, the larger the fall: -30.4 bp per average bar range at 3 bars (t -3.19) and -20.8 bp at 6 bars (t -2.12).
- **F4:** Both F2 and F3 hold in the earlier and later halves of the windows. The volume slope after upper sweeps over 6 bars is +45.9 bp (t 1.98) in w1-9 and +21.5 bp (t 1.30) in w10-18. The excess rise after lower sweeps over 3 bars is -53.2 bp (t -2.67) in w1-9 and -15.5 bp (t -1.19) in w10-18.
- **F5:** The plan's reject rule is met because of F2: the slope of excess fall on |forecast| has t -2.57 over 13,342 cases. The book lost money: Sharpe -2.27, a yearly return of -31.6 %. The idea's total move per case is -0.11 % against a trade cost of 0.31 %.
- **F6:** Upper-sweep reversal shows only in a calm market over 6 bars, +39.8 bp (t 2.13, 1,324 cases), and even there heavier volume grades it the wrong way (slope +27.7 bp, t 1.78). No volume-graded reversal exists anywhere in the data.
- **F7:** The largest graded moves found, about 26 to 30 bp per case, are near the 31 bp cost of a trade. A book on these effects would need its strongest cases to clear the cost.

## Ideas
- `133-03.c1_heavy-volume-upper-sweep-continuation` (from F2, F4, F7): When a 4-hour bar pushes above the highest high of the coin's previous 24 hours and closes back below it, the price rises over the next 24 hours, more the heavier that bar's volume is against the coin's average 4-hour volume over the past 5 days.
- `133-03.c2_deep-lower-sweep-continuation` (from F3, F4, F7): When a 4-hour bar pushes below the lowest low of the coin's previous 24 hours and closes back above it, the price falls over the next 12 hours, more the further that bar reached below the low against the coin's average 4-hour range over the past 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
