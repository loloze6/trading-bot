---
line: 7.c no effect
backtest: 064-01_falling-calm-stretch-keeps-falling_1d
idea tested: 064-01_falling-calm-stretch-keeps-falling
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4010 USD
---
## Findings
- **F1:** In the explore half's falling calm grid cases, the 5-day excess return is not graded by the 20-day stretch: its slope on the swing-scaled distance is +0.35 % per unit, t 1.05, 156 cases, which is the wrong sign. The middle bins break the order: (-1.5,-1] gives +2.31 %, t 0.97, and (-0.5,0] gives -3.30 %. Cases above the average also fall: (1,∞) gives -1.42 %, and the whole set averages -1.07 % over 189 cases. So the test's 0.80 t reflects a decline spread over the whole regime, not one carried by the stretch.
- **F2:** Only the deepest stretch keeps falling, and more clearly over 10 days than over 5. Cases with z ≤ -2 have an excess of -3.27 % over 5 days (t -2.05) and -5.11 % over 10 days (t -2.53, 49 cases). Over 10 days the z terciles are ordered -4.98 %, -3.22 %, -1.11 %, with the deepest tercile at t -1.95 when one day's cases are taken together.
- **F3:** The 5-day fall measured in the coin's own 5-day swing grades the next 5 days better than the 20-day stretch does. Its slope is +1.84 % per unit, t 2.25, on 156 cases. Its lowest tercile gives -4.01 % (t -2.41, days together) over 5 days and -5.20 % (t -2.10) over 10 days. The lowest quintile of the raw past 5-day return (median -11.2 %) gives -4.44 % over 5 days, t -2.58.
- **F4:** The continuation is concentrated in 2018 and 2019, and on BTC, LTC and XMR.
- **F5:** The idea's size cannot pay its cost as tested.

## Ideas
- `064-01.c1_calm-stretch-falls-ten-days` (from F2, F4, F5): In a falling, calm market, the further a coin's close stands below its 20-day average, measured in units of its 20-day standard deviation of daily returns, the larger its fall over the next 10 days.
- `064-01.c2_calm-swing-scaled-fall-continues` (from F3, F1, F5): In a falling, calm market, the larger a coin's fall over the past 5 days, measured in units of its own usual 5-day move, the larger its fall over the next 5 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
