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

## Consumption
7 ideas, 4.17 USD, 61.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.67 | 3.8 |
| step4_backtest | 0.00 | 33.7 |
| step5_verdict | 0.75 | 2.6 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.40 | 1.2 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 0.70 | 1.9 |
| step7_7.e | 1.13 | 2.6 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.c | 0.53 | 1.0 |
| common_record | 0.00 | 11.7 |
| similarity_check | 0.00 | 0.1 |
| portfolio_update | 0.00 | 2.9 |
