# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-02_month-start-volume-lifts-price | - | missing-components | - | - | - | - | 0.07 | 0.2 |
| 114-01_month-end-volume-lifts-start | - | plan | mismatch | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar, Trades per day) | - | - | 2.71 | 10.1 |

## Consumption
2 ideas, 2.77 USD, 10.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.57 | 1.2 |
| step4_backtest | 0.00 | 8.4 |
| step5_verdict | 0.20 | 0.7 |
| step6_check | 0.00 | 0.0 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
