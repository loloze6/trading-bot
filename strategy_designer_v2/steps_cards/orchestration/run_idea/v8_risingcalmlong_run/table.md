# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 133-01_up-day-volume-share-rise | - | plan | inconclusive (+1.33) | profitable enough | - | 7.b: 133-01.b1_up-volume-share-more-coins; 7.e: 133-01.e1_up-day-volume-intensity-tilt, 133-01.e2_up-volume-share-ten-days | 1.18 | 13.5 |
| 133-02_up-versus-down-day-volume | - | plan | inconclusive (+1.90) | profitable enough | - | 7.b: 133-02.b1_up-day-volume-lean-more-coins; 7.e: 133-02.e1_volume-lean-next-day-drift, 133-02.e2_volume-lean-three-day-drift | 1.18 | 13.5 |
| 133-03_up-volume-share-shift-rise | - | missing-components | - | - | - | - | 0.23 | 1.2 |
| 133-01.e1_up-day-volume-intensity-tilt | 133-01_up-day-volume-share-rise | plan | confirmed (+2.34) | profitable enough | - | - | 0.26 | 33.0 |
| 133-02.e1_volume-lean-next-day-drift | 133-02_up-versus-down-day-volume | plan | confirmed (+2.05) | profitable enough | - | - | 0.26 | 33.4 |
| 133-01.e2_up-volume-share-ten-days | 133-01_up-day-volume-share-rise | plan | inconclusive (+1.81) | profitable enough | - | 7.b: 133-01.e2.b1_up-volume-share-more-coins; 7.e: 133-01.e2.e1_quietest-coins-rise-most | 1.07 | 12.8 |

## Consumption
6 ideas, 4.19 USD, 107.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.63 | 2.7 |
| step4_backtest | 0.00 | 52.1 |
| step5_verdict | 0.90 | 2.7 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 1.10 | 2.3 |
| step7_7.e | 1.56 | 3.2 |
| common_record | 0.00 | 36.4 |
| similarity_check | 0.00 | 0.2 |
| portfolio_update | 0.00 | 7.4 |
