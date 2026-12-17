# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_fitted-autocorrelation-next-day-forecast | - | plan | inconclusive (-1.31) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1_positive-autocorrelation-day-reverses | 0.70 | 14.5 |
| 133-02_positive-autocorrelation-continuation | - | plan | no effect (-1.71) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_positive-autocorrelation-day-reverses, 133-02.c2_positive-autocorrelation-down-day-rebound | 0.74 | 14.6 |

## Consumption
2 ideas, 1.44 USD, 29.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.24 | 1.2 |
| step4_backtest | 0.00 | 24.2 |
| step5_verdict | 0.39 | 1.3 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.41 | 1.0 |
| step7_7.b | 0.41 | 1.1 |
