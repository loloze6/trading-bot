# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-03_thinner-hours-larger-reversal | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01_quiet-hour-rise-reverses | - | plan | no effect (-0.99) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_quiet-hour-fall-rebounds, 133-01.c2_quiet-hour-move-fades-early | 2.03 | 24.7 |
| 133-02_quiet-hour-fall-rebounds | - | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | - | 0.42 | 24.2 |

## Consumption
3 ideas, 2.53 USD, 49.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.72 | 2.1 |
| step4_backtest | 0.00 | 43.1 |
| step5_verdict | 0.43 | 1.9 |
| step6_check | 0.00 | 0.7 |
| chart_files | 0.00 | 0.4 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.38 | 1.1 |
