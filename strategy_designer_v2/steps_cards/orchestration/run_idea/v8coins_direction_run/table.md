# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_feeble-rebound-after-sharp-drop | - | plan | no effect (+0.45) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | reduces the cause (+0.42 in the window, +1.24 outside, confirmed outside) | - | 7.c: 133-01.c1_feeble-rebound-catches-up | 2.19 | 13.9 |

## Consumption
1 ideas, 2.19 USD, 13.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.41 | 1.3 |
| step4_backtest | 0.00 | 10.9 |
| step5_verdict | 0.21 | 0.6 |
| step6_check | 0.00 | 0.0 |
| chart_files | 0.00 | 0.0 |
| judge | 0.00 | 0.2 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.57 | 0.9 |
