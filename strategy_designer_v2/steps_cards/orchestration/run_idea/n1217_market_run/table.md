# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_lag-market-day-rebounds | - | plan | no effect (+0.77) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_lag-rebounds-next-day, 133-01.c2_market-day-gives-back | 0.82 | 14.4 |

## Consumption
1 ideas, 0.82 USD, 14.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.09 | 0.4 |
| step4_backtest | 0.00 | 12.1 |
| step5_verdict | 0.18 | 0.5 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.c | 0.56 | 1.2 |
