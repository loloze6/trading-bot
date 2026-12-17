# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-02_quiet-hour-fall-rebounds | - | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-03_thinner-hours-larger-reversal | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01_quiet-hour-rise-reverses | - | plan | no effect (-0.99) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_quiet-hour-fall-rebounds, 133-01.c2_quiet-hour-move-fades-early | 2.03 | 24.7 |

## Consumption
3 ideas, 2.20 USD, 25.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.61 | 1.7 |
| step4_backtest | 0.00 | 21.4 |
| step5_verdict | 0.20 | 0.8 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.38 | 1.1 |
