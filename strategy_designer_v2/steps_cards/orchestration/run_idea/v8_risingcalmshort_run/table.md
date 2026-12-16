# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 133-01_down-day-volume-share-fall | - | plan | no effect (+0.69) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 133-01.c1_down-volume-share-three-day-fall | 2.03 | 11.5 |
| 133-02_down-day-volume-weight-fall | - | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-02.b1_down-volume-skew-more-coins | 0.64 | 13.3 |
| 133-03_shift-to-down-volume-fall | - | missing-components | - | - | - | - | 0.08 | 0.3 |
| 133-04_absorbed-supply-drift-fall | - | plan | inconclusive (-1.64) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-04.b1_down-volume-share-ten-day-fall, 133-04.b2_down-volume-share-five-day-fall | 0.67 | 12.6 |
| 126-02.e3.e1.e1_light-volume-rise-fades | 126-02.e3.e1_heavy-day-move-size-continues | untestable | - | - | - | - | 0.07 | 0.2 |

## Consumption
5 ideas, 3.49 USD, 37.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.63 | 1.6 |
| step4_backtest | 0.00 | 31.6 |
| step5_verdict | 0.60 | 1.8 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.74 | 1.7 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.53 | 1.0 |
