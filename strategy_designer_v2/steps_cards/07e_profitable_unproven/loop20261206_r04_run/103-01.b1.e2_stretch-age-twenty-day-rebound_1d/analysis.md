---
line: 7.e profitable but not proven
backtest: 103-01.b1.e2_stretch-age-twenty-day-rebound_1d
idea tested: 103-01.b1.e2_stretch-age-twenty-day-rebound
step 5: inconclusive
step 6: profitable enough
mode: one call
explorations: 2
cost: 0.4415 USD
---
## Findings
- **F1:** Most of the book's gain is simply being long the coin while it is in the regime: on its 406 regime coin-days the book made 42.0 bps a day (t 3.23), but holding the same coins on those days made 55.8 bps. All 11 regime stretches seen rose in total (summed daily return min +0.1 %, median +25 %), so the book only beat holding by a Sharpe of 0.058.
- **F2:** The gain rests on few days and one period: the top 10 coin-days give 0.92 and the top 20 give 1.47 of a total 1.70 summed gain, while the bottom 10 give -0.58. Window w17 (year 2021, 4 coins, 184 of 406 coin-days) gives 0.91 of it. Without w17 the book makes 35.7 bps a day, t 2.01.
- **F3:** The return inside the regime grows with the stretch's age. The coin's next-day return was -2.6 bps on days 1–20 of a stretch (204 coin-days), +82 bps on days 21–40 (151) and +204 bps on days 41–60 (50). The excess over the coin's mean is positive in all 5 windows with days 21–40 and in both windows with days 41+ (w10 +278 bps, w17 +179 bps), while days 1–20 are negative in 3 of 6 windows.
- **F4:** Age grades the shorter horizons more clearly than the plan's 20 days. On non-overlapping grids, the slope of the excess forward return on stretch age has t 2.63 over 5 days (79 cases, mean excess +2.4 %) and t 2.42 over 10 days (39 cases), against t 1.65 over 20 days (19 cases). The 5-day slope stays positive in w17 (t 2.24, 37 cases) and outside it (t 1.56, 42 cases).
- **F5:** The test measured the forecast, not the age, and the forecast is saturated. 368 of the 406 regime coin-days sit at forecast 15–20, so the 5-day slope on the forecast has t 0.75 where the slope on the age itself has t 2.63. The plan's depth check also had no cases (0 with depth, because the windows are too short for a 200-day mean).
- **F6:** Depth does not beat age, but the two cannot be separated here. The 60-day drawdown alone has t 1.91 at 5 days. Fitted together at 5 days, age has t 1.16 and drawdown t 0.48 (70 cases). The deepest drawdown quartile (-68 % to -45 %) had the weakest 5-day return (-0.2 %), against +6.3 % in the -31 % to -13 % quartile.

## Ideas
- `103-01.b1.e2.e1_stretch-age-five-day-rebound` (from F3, F4, F5): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 5 days.
- `103-01.b1.e2.e2_stretch-age-ten-day-rebound` (from F3, F4, F6): In a falling, agitated market, the more days a coin has spent in its current falling, agitated stretch, the larger its rise over the next 10 days.

Explorations: `exploration/` (each round's function and its result). Ideas: `ideas/`.
