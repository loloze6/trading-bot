# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_light-volume-pullback-resumes | - | missing-components | - | - | - | - | 0.06 | 0.3 |
| 102-02_thinning-pullback-volume-rebound | - | missing-components | - | - | - | - | 0.07 | 0.3 |
| 092-01.e1.e1.e2_calm-long-run-pause-continuation | 092-01.e1.e1_calm-run-pause-ten-days | untestable | - | - | - | - | 0.20 | 1.5 |
| 058-03.b1.d1_calm-rise-moderate-stretch | 058-03.b1_calm-rise-continuation-all-coins | plan | no effect (-1.02) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 058-03.b1.d1.c1_calm-stretch-keeps-rising, 058-03.b1.d1.c2_calm-stretch-ten-day-continuation | 0.85 | 12.2 |
| 058-03.b1.d2_calm-rise-longer-hold | 058-03.b1_calm-rise-continuation-all-coins | plan | inconclusive (+1.89) | profitable enough | - | 7.b: 058-03.b1.d2.b1_calm-rise-stretch-three-days, 058-03.b1.d2.b2_furthest-stretched-calm-rise-continuation; 7.e: 058-03.b1.d2.e1_calm-rise-signed-average-distance; 7.g: 058-03.b1.d2.g1_calm-rise-quieting-continuation | 1.57 | 12.0 |
| 058-03.b1.d2.e1_calm-rise-signed-average-distance | 058-03.b1.d2_calm-rise-longer-hold | plan | confirmed (+2.49) | profitable enough | - | - | 0.25 | 23.9 |
| 061-01.d1.d1_rising-calm-big-day-follow-through | 061-01.d1_calm-big-up-day-long-only | plan | inconclusive (+1.88) | profitable enough | - | 7.b: 061-01.d1.d1.b1_rising-calm-big-day-all-coins; 7.e: no ideas: The book is paid by the drift of rising calm markets (F1, F2) plus a few trades in two windows (F5), and its only consistent timing lean is the 20-day stretch continuation that the map already holds in rising calm long (F6), while the brief's single big-day follow-through is not stable across grids or horizons (F3, F4). | 1.17 | 11.7 |
| 063-01.d2_rising-calm-big-day | 063-01_calm-big-up-day-continues | plan | inconclusive (+1.25) | profitable enough | - | 7.b: 063-01.d2.b1_rising-calm-big-day-more-coins; 7.e: 063-01.d2.e1_calm-rise-strong-week-continues; 7.g: no ideas: In rising calm, long, the big-day effect is ungraded and indistinguishable from chance, and no other angle stands out from chance after this many looks. The one near-significant pattern, nearness to the 60-day high (t 2.41), repeats the nearness-to-high ideas the map already holds in rising calm long. | 1.70 | 12.1 |

## Consumption
8 ideas, 5.87 USD, 74.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.74 | 4.2 |
| step4_backtest | 0.00 | 41.3 |
| step5_verdict | 0.93 | 3.1 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.91 | 2.2 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 1.05 | 2.9 |
| step7_7.e | 1.71 | 4.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.c | 0.53 | 1.1 |
| common_record | 0.00 | 11.7 |
| similarity_check | 0.00 | 0.1 |
| portfolio_update | 0.00 | 2.9 |
