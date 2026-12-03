---
line: 7.c no effect
backtest: 097-03_rise-times-close-height-fade_1d
idea tested: 097-03_rise-times-close-height-fade
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4422 USD
---
## Findings
- **F1:** The tested idea showed no effect on the full data: an unusual move of +0.04 % per case in the short direction, with t 0.12 over 498 days. On the explore half, though, the plan's own cases (132 cases on 103 days, all on up days in choppy calm) fell by 1.29 % beyond drift over 2 days, with t 2.14 in the short direction. The fade is there on these four coins and windows and is cancelled by the windows and coins held back, so the result rests on part of the data only.
- **F2:** Inside choppy calm, the fade is graded by how high the close sits in the day's range. Up days are taken on the 2-day grid:
- **F3:** The rise's size adds no grade, which is why the product failed its supporting check (larger minus smaller half: -1.03 %). The score quintiles of up days gave 2-day unusual moves of -0.10, -2.36, -1.33, -2.87 and -2.30 %. Among rise-size terciles:
- **F4:** The top-quarter close fade shows on every coin and every year of the explore half.
- **F5:** The fade belongs to the regime. Outside choppy calm, up days on the same score show no fade over 2 days: quintiles run -0.07, +0.33, +0.46, +1.19 (t 2.27) and -0.45 %, with 190 cases each.
- **F6:** Two days is the horizon where the fade is clearest.
- **F7:** The fade is large against the cost of a trade. In the top-quarter case its total 2-day move of -2.68 % per case is about 8 times the 0.34 % a trade cost this backtest. The tested product's total move was -0.10 %, -0.3 times that cost, because it diluted the high closes with large rises that closed mid-range.

## Ideas
- `097-03.c1_high-close-fades-choppy-calm` (from F2, F3, F4, F5, F6, F7): In a choppy, calm market, an up day is followed by a fall over the next 2 days that grows with how high the close sits in the day's range, whatever the size of the day's rise; an up day closing at its high falls most.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
