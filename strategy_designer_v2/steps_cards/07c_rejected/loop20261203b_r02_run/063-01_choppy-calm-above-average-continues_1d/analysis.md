---
line: 7.c no effect
backtest: 063-01_choppy-calm-above-average-continues_1d
idea tested: 063-01_choppy-calm-above-average-continues
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 3
cost: 0.5871 USD
---
## Findings
- **F1:** The tested continuation is not in the data. In choppy calm markets, on the 10-day grid above the average, the slope of the excess return on the swing-scaled distance is 0.0035 (t 0.36, 29 cases), and the mean excess return is −1.65 %. The graded forecast × excess has t −0.44 over 18 days, and the verdict's own measure has t 0.79 over 132 cases (unusual move +0.84 %, t 0.64).
- **F2:** What the market did instead in choppy calm was give back. On every bucket above the average the 10-day excess return is negative (−0.9 %, −3.1 %, −1.4 % for distances 0–1, 1–2 and over 2). At 20 days the above side loses −11.3 % excess (15 cases), and the z-scored forecast × excess has t −2.48, though only on 5 days.
- **F3:** The continuation the idea describes lives outside the regime, not inside it. Outside choppy calm the slope of the excess return on distance is positive at 3, 5 and 10 days (t 2.59, 2.96, 2.84 over 1036, 626 and 308 cases), and above the average at 10 days it is 0.024 (t 2.66, 155 cases).
- **F4:** Below the average in choppy calm the grading runs the other way: the deeper the close sits below its 20-day average, the higher the excess return that follows. The slope on depth is positive at every horizon:
- **F5:** The deeper-is-better grading on the below side comes with a negative level for most cases:
- **F6:** The evidence is thin and uneven:

## Ideas
- `063-01.c1_choppy-calm-deep-dip-rebound` (from F4, F5, F2): In a choppy, calm market, the farther a coin's close stands below its 20-day average price, measured in units of its own 20-day standard deviation of daily returns, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
