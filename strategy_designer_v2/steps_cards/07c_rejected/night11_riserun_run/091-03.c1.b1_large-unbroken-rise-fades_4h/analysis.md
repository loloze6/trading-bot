---
line: 7.c no effect
backtest: 091-03.c1.b1_large-unbroken-rise-fades_4h
idea tested: 091-03.c1.b1_large-unbroken-rise-fades
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4892 USD
---
## Findings
- **F1:** In a falling market the plan's own situation barely grades the fall. Across quintiles of the unbroken run's gain (in usual 4h moves), the unusual 1-day move on the short side was +0.50 %, +0.13 %, +0.55 %, +0.54 % and +1.12 %, rising only in the top quintile (t 2.54, 266 cases, 178 days). The slope on the run's gain was +16 bp per usual move (t 1.53, 1331 cases, 647 days). That is near the step-5 verdict (slope t -0.84 on the standardised, squared forecast), and suggests the transforms also blurred what little grading there is.
- **F2:** The number of up bars in the run does not grade the fall. The 1-day unusual short move was +0.25 % after 1 bar, +1.27 % after 2 (t 3.55), +0.29 % after 3, +0.40 % after 4 and +1.71 % after 5 or more (t 2.09, 42 cases), so the brief's "longer run, larger fall" is not in the bars.
- **F3:** What the market does instead is fade the size of the coin's last-day move, whatever its bars. In a falling market the slope of the 1-day unusual short move on the coin's 6-bar (1-day) return, in usual moves, was +55.6 bp (t 3.34, 2957 cases, 968 days). The last 4h bar alone gave t 1.70 and the 3-day return gave t 0.89.
- **F4:** The fade is graded on the rise side. Over quintiles of the prior 1-day return, the unusual short move was -0.72 % (t -2.15, after the largest falls), then +0.47 %, +0.27 %, +0.42 % and +0.88 % (t 2.81, 592 cases, 325 days) after the largest rises. On rising days only, the slope was +59.8 bp (t 1.74, 1391 cases).
- **F5:** Rises with no down bar are almost absent among large 1-day rises in a falling market (16 of 495 top-tercile cases), so the brief's unbroken-run situation is a rare corner of the effect. Mixed-bar rises in the upper two terciles faded by +0.75 % (t 2.66) and +0.74 % (t 2.01) over the next day.
- **F6:** The 1-day fade holds in both agitation states and most coins and years:
- **F7:** Outside a falling market the same slope was weaker (+43 bp, t 1.82). There the top quintile of the unbroken-run gain was followed by a rise (unusual short -0.79 %, t -1.63), so the fade lives in the falling profile.
- **F8:** The longer horizons add nothing. At 2 days the slope on the 1-day return was t 1.31 and at 3 days t 0.87, with the run's gain at t 1.44 and t 1.19. In a falling market the last 4h bar's rise gave t 2.13 at 2 days. The largest-rise quintile's +0.88 % fade over 1 day is about 3.7 times the 0.24 % cost of a trade.

## Ideas
- `091-03.c1.b1.c1_falling-market-one-day-bounce-fades` (from F3, F4, F5, F6): In a falling market, the larger the coin's gain over its last day of 4-hour bars, whether or not down bars are mixed in, the larger its fall over the next day.
- `091-03.c1.b1.c2_agitated-downtrend-bounce-fades` (from F3, F6): In a falling, agitated market, the larger the coin's gain over its last day of 4-hour bars, the larger its fall over the next day.
- `091-03.c1.b1.c3_big-up-bar-fades` (from F8, F3): In a falling market, the larger the rise of the coin's last 4-hour bar, the larger its fall over the next two days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
