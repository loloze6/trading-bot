# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 092-01.e1.e1.e2_calm-long-run-pause-continuation | 092-01.e1.e1_calm-run-pause-ten-days | untestable | - | - | - | - | 0.20 | 1.5 |
| 058-03.b1.d1_calm-rise-moderate-stretch | 058-03.b1_calm-rise-continuation-all-coins | plan | no effect (-1.02) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 058-03.b1.d1.c1_calm-stretch-keeps-rising, 058-03.b1.d1.c2_calm-stretch-ten-day-continuation | 0.85 | 12.2 |
| 058-03.b1.d2_calm-rise-longer-hold | 058-03.b1_calm-rise-continuation-all-coins | plan | inconclusive (+1.89) | profitable enough | - | 7.b: 058-03.b1.d2.b1_calm-rise-stretch-three-days, 058-03.b1.d2.b2_furthest-stretched-calm-rise-continuation; 7.e: 058-03.b1.d2.e1_calm-rise-signed-average-distance; 7.g: 058-03.b1.d2.g1_calm-rise-quieting-continuation | 1.57 | 12.0 |
| 058-03.b1.d2.e1_calm-rise-signed-average-distance | 058-03.b1.d2_calm-rise-longer-hold | plan | confirmed (+2.49) | profitable enough | - | - | 0.25 | 23.9 |
| 061-01.d1.d1_rising-calm-big-day-follow-through | 061-01.d1_calm-big-up-day-long-only | plan | inconclusive (+1.88) | profitable enough | - | 7.b: 061-01.d1.d1.b1_rising-calm-big-day-all-coins; 7.e: no ideas: The book is paid by the drift of rising calm markets (F1, F2) plus a few trades in two windows (F5), and its only consistent timing lean is the 20-day stretch continuation that the map already holds in rising calm long (F6), while the brief's single big-day follow-through is not stable across grids or horizons (F3, F4). | 1.17 | 11.7 |
| 063-01.d2_rising-calm-big-day | 063-01_calm-big-up-day-continues | plan | inconclusive (+1.25) | profitable enough | - | 7.b: 063-01.d2.b1_rising-calm-big-day-more-coins; 7.e: 063-01.d2.e1_calm-rise-strong-week-continues; 7.g: no ideas: In rising calm, long, the big-day effect is ungraded and indistinguishable from chance, and no other angle stands out from chance after this many looks. The one near-significant pattern, nearness to the 60-day high (t 2.41), repeats the nearness-to-high ideas the map already holds in rising calm long. | 1.70 | 12.1 |
| 063-01.d2.e1_calm-rise-strong-week-continues | 063-01.d2_rising-calm-big-day | plan | no effect (+0.84) | profitable enough | - | 7.c: 063-01.d2.e1.c1_calm-uptrend-strong-week-continues, 063-01.d2.e1.c2_calm-uptrend-big-day-continues; 7.e: 063-01.d2.e1.e1_calm-rise-strong-week-long | 1.07 | 11.1 |
| 063-01.d2.e1.e1_calm-rise-strong-week-long | 063-01.d2.e1_calm-rise-strong-week-continues | plan | no effect (+0.70) | profitable enough | - | 7.c: 063-01.d2.e1.e1.c1_calm-rise-big-day-continues, 063-01.d2.e1.e1.c2_strongest-calm-weeks-continue; 7.e: 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength, 063-01.d2.e1.e1.e2_calm-rise-big-day-continues | 1.07 | 11.3 |
| 102-01_light-volume-pullback-resumes | - | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 102-01.b1_light-pullback-more-coins | 1.73 | 10.8 |
| 102-02_thinning-pullback-volume-rebound | - | plan | no effect (+0.48) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 102-02.c1_light-pullback-volume-10-day-resumption, 102-02.c2_shallow-pullback-resumes-trend; 7.g: no ideas: Across the forecast, the brief's pullback-to-advance volume ratio, 16 bar features (on all cases and on pullbacks), weekdays, coins, windows and the book's best and worst days in rising calm, no pattern stands out beyond what about 32 tests on 188 cases would give by chance. The volume reading of pullbacks shows no graded resumption (F1, F2), so the theme's effect is not in this data. | 1.21 | 14.5 |
| 102-01.b1_light-pullback-more-coins | 102-01_light-volume-pullback-resumes | plan | no effect (-0.07) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 102-01.b1.c1_light-pullback-resumes-slower, 102-01.b1.c2_shallow-pullback-keeps-rising; 7.g: no ideas: The volume-fade effect is absent (F1). The only pattern that comes near standing out after more than 12 angles is continuation near the 10-day high, which is at chance level and already held in rising calm long by several mapped strategies (F3). Nothing else separates from noise (F4), so no new idea on or off the theme is supported. | 1.03 | 13.6 |
| 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength | 063-01.d2.e1.e1_calm-rise-strong-week-long | plan | inconclusive (+1.85) | profitable enough | - | 7.b: 063-01.d2.e1.e1.e1.b1_calm-rise-week-strength-more-coins; 7.e: 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation, 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues | 0.88 | 13.3 |
| 063-01.d2.e1.e1.e2_calm-rise-big-day-continues | 063-01.d2.e1.e1_calm-rise-strong-week-long | plan | inconclusive (+1.00) | profitable enough | - | 7.b: 063-01.d2.e1.e1.e2.b1_calm-rise-big-day-more-coins, 063-01.d2.e1.e1.e2.b2_calm-rise-big-day-five-days; 7.e: 063-01.d2.e1.e1.e2.e1_calm-rise-big-day-five-days, 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days | 1.01 | 13.6 |
| 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation | 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength | plan | no effect (+0.82) | profitable enough | - | 7.c: 063-01.d2.e1.e1.e1.e1.c1_calm-uptrend-rise-only-continuation, 063-01.d2.e1.e1.e1.e1.c2_calm-uptrend-two-week-rise-continues, 063-01.d2.e1.e1.e1.e1.c3_calm-uptrend-big-down-day-rebound; 7.e: 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation, 063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation | 1.14 | 13.3 |
| 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues | 063-01.d2.e1.e1.e1_calm-rise-raw-week-strength | plan | inconclusive (+1.33) | profitable enough | - | 7.b: 063-01.d2.e1.e1.e1.e2.b1_calm-two-week-rise-more-coins; 7.e: 063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues, 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues | 1.18 | 14.0 |
| 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days | 063-01.d2.e1.e1.e2_calm-rise-big-day-continues | plan | inconclusive (+1.72) | profitable enough | - | 7.b: 063-01.d2.e1.e1.e2.e2.b1_raw-swing-rise-more-coins, 063-01.d2.e1.e1.e2.e2.b2_swing-rise-continues-immediately; 7.e: 063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days, 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most | 1.16 | 13.5 |
| 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation | 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation | plan | no effect (+0.56) | profitable enough | - | 7.c: 063-01.d2.e1.e1.e1.e1.e1.c1_calm-strong-week-continues-5d, 063-01.d2.e1.e1.e1.e1.e1.c2_calm-strongest-weeks-continue-convexly; 7.e: 063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week, 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues | 1.09 | 12.6 |
| 063-01.d2.e1.e1.e1.e2.e1_calm-rise-exceptional-burst-continues | 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues | plan | not observable | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.a: 063-01.d2.e1.e1.e1.e2.e1.a1_calm-burst-all-coins | 0.63 | 10.3 |
| 063-01.d2.e1.e1.e2.e2.e1_signed-swing-day-five-days | 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days | plan | inconclusive (+1.55) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.b: 063-01.d2.e1.e1.e2.e2.e1.b1_signed-swing-day-more-coins | 0.47 | 10.5 |
| 063-01.d2.e1.e1.e1.e1.e2_calm-ten-day-rise-continuation | 063-01.d2.e1.e1.e1.e1_calm-rise-week-ten-day-continuation | plan | confirmed (+2.47) | profitable enough | - | - | 0.26 | 23.2 |
| 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues | 063-01.d2.e1.e1.e1.e2_calm-two-week-rise-continues | plan | inconclusive (+1.84) | profitable enough | - | 7.b: 063-01.d2.e1.e1.e1.e2.e2.b1_calm-big-rise-more-coins; 7.e: 063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days, 063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues | 1.10 | 10.9 |
| 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most | 063-01.d2.e1.e1.e2.e2_raw-swing-rise-ten-days | plan | no effect (+0.30) | profitable enough | - | 7.c: 063-01.d2.e1.e1.e2.e2.e2.c1_calm-uptrend-big-day-continues, 063-01.d2.e1.e1.e2.e2.e2.c2_calm-uptrend-big-day-ten-days; 7.e: 063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues | 1.13 | 11.3 |
| 063-01.d2.e1.e1.e1.e1.e1.e1_calm-rise-slow-swing-week | 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation | plan | no effect (+0.45) | profitable enough | - | 7.c: 063-01.d2.e1.e1.e1.e1.e1.e1.c1_calm-rise-swing-week-continues, 063-01.d2.e1.e1.e1.e1.e1.e1.c2_calm-rise-week-short-follow; 7.e: 063-01.d2.e1.e1.e1.e1.e1.e1.e1_calm-rise-raw-week-continuation | 1.26 | 11.7 |
| 063-01.d2.e1.e1.e1.e2.e2.e1_calm-big-day-five-days | 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues | plan | no effect (+0.78) | profitable enough | - | 7.c: 063-01.d2.e1.e1.e1.e2.e2.e1.c1_calm-uptrend-dip-rebounds, 063-01.d2.e1.e1.e1.e2.e2.e1.c2_calm-big-day-ten-days; 7.e: 063-01.d2.e1.e1.e1.e2.e2.e1.e1_calm-rise-outsized-day-convexity | 1.05 | 10.7 |
| 063-01.d2.e1.e1.e2.e2.e2.e1_calm-swing-scaled-rise-continues | 063-01.d2.e1.e1.e2.e2.e2_quietest-coins-rise-most | plan | confirmed (+2.36) | profitable enough | - | - | 0.28 | 22.1 |
| 063-01.d2.e1.e1.e1.e1.e1.e2_calm-rise-big-day-continues | 063-01.d2.e1.e1.e1.e1.e1_calm-rise-week-long-continuation | plan | inconclusive (+1.84) | profitable enough | - | 7.b: 063-01.d2.e1.e1.e1.e1.e1.e2.b1_calm-rise-continues-more-coins; 7.e: 063-01.d2.e1.e1.e1.e1.e1.e2.e1_recent-big-day-continues | 1.16 | 10.7 |
| 063-01.d2.e1.e1.e1.e2.e2.e2_calm-five-day-rise-continues | 063-01.d2.e1.e1.e1.e2.e2_calm-big-day-rise-continues | plan | inconclusive (+1.87) | profitable enough | - | 7.b: 063-01.d2.e1.e1.e1.e2.e2.e2.b1_calm-five-day-rise-more-coins; 7.e: 063-01.d2.e1.e1.e1.e2.e2.e2.e1_calm-extreme-rise-convex-continuation | 0.89 | 10.6 |

## Consumption
27 ideas, 26.54 USD, 346.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.48 | 12.8 |
| step4_backtest | 0.00 | 224.2 |
| step5_verdict | 4.82 | 15.9 |
| step6_check | 0.00 | 1.1 |
| chart_files | 0.00 | 0.5 |
| step7_7.g | 1.70 | 4.3 |
| step7_7.a | 0.35 | 1.0 |
| step7_7.b | 3.79 | 10.8 |
| step7_7.e | 8.02 | 21.6 |
| step7_7.d | 0.00 | 0.3 |
| step7_7.c | 4.38 | 12.0 |
| common_record | 0.00 | 34.7 |
| similarity_check | 0.00 | 0.3 |
| portfolio_update | 0.00 | 7.3 |
