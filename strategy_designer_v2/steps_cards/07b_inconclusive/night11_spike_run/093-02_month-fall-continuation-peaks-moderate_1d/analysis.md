---
line: 7.b inconclusive
backtest: 093-02_month-fall-continuation-peaks-moderate_1d
idea tested: 093-02_month-fall-continuation-peaks-moderate
step 5: inconclusive
step 6: not profitable enough
mode: one call
explorations: 2
cost: 0.3873 USD
---
## Findings
- **F1:** The test's result points the way the idea predicts but is far too small to tell from zero: the main measure is +0.32 % with t 1.15 over 964 days, and the idea's size is +0.12 % per case (t 0.50, 1444 days, strength 0.007), well under the 0.32 % one trade costs.
- **F2:** The hump the idea describes is in the data when depth is the plain 30-day return over the coin's usual 30-day move. Over 3 days, moderate falls (depth -1.5 to -0.3) continue by +1.12 % (t 1.81, 816 cases, 286 days) and extreme falls (below -1.5) rebound by 2.49 % (t -0.98, 69 cases). Moderate minus the rest has a Welch t of 3.01.
- **F3:** The plan's extra standardisation against the last 60 days moved the groups away from that depth, which is why its supporting check found nothing. Its "extreme" bin (post_pipeline at or below -15) continued by +0.93 % (t 1.65, 242 cases) instead of fading, and the check read -0.04.
- **F4:** The continuation after moderate falls grows with the horizon and passes the bar past 3 days. In the short direction above drift it is +1.12 % over 3 days, +2.22 % over 5 days (t 2.22, 494 cases), +2.77 % over 7 days and +3.68 % over 10 days (t 2.36, 256 cases, 91 days). Over 10 days, extreme falls rebound by 16.98 % (t -2.72, 28 cases, 11 days), and moderate minus the rest has a Welch t of 3.35.
- **F5:** The 7-day continuation after moderate falls is not one coin or one year. It is positive in 8 of 10 coins, strongest in DOGE (+12.9 %, t 4.15) and DOT (+9.3 %, t 2.53). It is positive in every year but 2017, which has only 7 cases.
- **F6:** The shallowest falls (depth -0.3 to 0) carry almost nothing: -0.36 % over 3 days (t -0.66, 249 cases) and +0.92 % over 7 days (t 0.47). They dilute the forecast-weighted measure.

## Ideas
- `093-02.b1_moderate-month-fall-ten-day-continuation` (from F2, F3, F4, F5, F6): After a coin's 30-day return falls below zero, measured in its own usual daily moves, its fall over the next 10 days grows as the monthly fall deepens to a moderate size. Past that size it shrinks again, so the largest collapses are followed by smaller falls than moderate slides.
- `093-02.b2_month-fall-hump-more-coins` (from F1, F5): After a coin's 30-day return falls below zero, measured in its own usual daily moves, its fall over the next 3 days grows as the monthly fall deepens to a moderate size. Past that size it shrinks again, so the largest collapses are followed by smaller falls than moderate slides.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
