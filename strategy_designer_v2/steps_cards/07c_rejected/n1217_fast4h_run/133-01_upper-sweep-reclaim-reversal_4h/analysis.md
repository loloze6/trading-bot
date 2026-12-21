---
line: 7.c no effect
backtest: 133-01_upper-sweep-reclaim-reversal_4h
idea tested: 133-01_upper-sweep-reclaim-reversal
step 5: no effect
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.4747 USD
---
## Findings
- **F1:** At the plan's horizon of 12 hours (3 bars), an upper sweep that closes back inside shows no lean back into the range: -3.3 bps against drift (t -0.39, 5972 cases, 1655 days). At 4 hours it leans the other way, -6.1 bps (t -1.49). Only at 24 hours (6 bars) does it lean back, +20.0 bps (t 1.40, 5037 cases), and at 48 hours the lean fades to +9.0 bps (t 0.40).
- **F2:** Volume works against the brief. On upper sweep-and-reclaim bars, the move back into the range falls as the bar's volume against its prior 30 bars rises: the rank correlation is negative at every horizon (z -4.18 at 4 hours, -3.72 at 12 hours, -2.85 at 24 hours, -3.33 at 48 hours). In the top volume quintile the price keeps rising: -36.9 bps over 12 hours (t -2.14, 1153 cases), -45.0 bps over 24 hours (t -1.76) and -83.3 bps over 48 hours (t -1.90).
- **F3:** Upper sweep-and-reclaim bars on light-to-middle volume (quintiles 0 to 2) do fall back over 24 hours: +42.6 bps (t 1.73), +37.0 bps (t 1.56) and +62.9 bps (t 2.97) against drift, each on about 972 cases. Over 12 hours the same quintiles give only +4.9, +20.6 and +18.4 bps (t at most 1.56).
- **F4:** The idea's grading points the wrong way. A deeper pierce gives less reversal: the 12-hour terciles go +7.0, -7.3 and -9.6 bps, and the rank correlation is z -0.98 at 12 hours and -2.95 at 48 hours. A firmer close back also gives less reversal: the close-back terciles go +6.8, -2.7 and -14.1 bps over 12 hours, and the correlation with the close's distance past the level is z +1.76.
- **F5:** The lower mirror also fails, and continues instead of reverting. Lower sweep-and-reclaim bars move on downward by -16.8 bps over 12 hours (t -1.56, 5624 cases) and -14.6 bps over 4 hours (t -2.39). This is concentrated in a rising market: -23.2 bps over 4 hours (t -2.30, 2448 cases) and -41.6 bps over 12 hours (t -2.41, 2143 cases). In a falling market the same bars lean the other way, +6.2 bps over 12 hours (t 0.49).
- **F6:** Among lower sweep-and-reclaim bars, the further the close came back above the broken low, the weaker the downward continuation. The 12-hour terciles from shallowest to firmest close back give -18.8 bps (t -1.78), -29.5 bps (t -2.29) and -2.1 bps (t -0.11).
- **F7:** Off the theme, upper sweeps that close beyond the high on heavy volume carry on upward. In the top volume quintile the move is -115.9 bps over 12 hours (t -2.61). In a rising market, among the top two quintiles, it is -142.1 bps (t -2.51).
- **F8:** Results swing by year and by coin. The upper sweep-and-reclaim 12-hour move ranges from -81.3 bps in 2017 (t -2.55) to +29.3 bps in 2018 (t 1.37). Across coins it runs from +25 to +37 bps on ADA and AAVE to -15 to -22 bps on LTC and ZEC, with no coin's t above 1.3.

## Ideas
- `133-01.c1_heavy-volume-upper-sweep-continues` (from F2, F1, F7): When a 4-hour bar's high goes above the highest high of the coin's previous 24 hours and the bar then closes back below that high, the price keeps rising over the next 12 hours, and the rise is larger the heavier the bar's volume is against the coin's bars of the previous five days.
- `133-01.c2_light-volume-upper-sweep-fades` (from F3, F1, F2): When a 4-hour bar's high goes above the highest high of the coin's previous 24 hours and the bar then closes back below that high, the price falls over the next 24 hours, and the fall is larger the lighter the bar's volume is against the coin's bars of the previous five days.
- `133-01.c3_rising-market-lower-sweep-continues` (from F5, F6): In a rising market, when a 4-hour bar's low goes below the lowest low of the coin's previous 24 hours and the bar then closes back above that low, the price keeps falling over the next 12 hours, and the fall is larger the nearer to that low the bar closed.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
