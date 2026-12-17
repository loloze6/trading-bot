# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_much-tested-low-gives-way | - | plan | inconclusive (+1.19) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1_tested-low-breaks-when-falling, 133-01.b2_tested-low-more-coins | 0.91 | 15.0 |
| 133-02_much-tested-high-gives-way | - | plan | no effect (-0.54) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_much-tested-low-gives-way-falling | 0.95 | 15.7 |

## Consumption
2 ideas, 1.85 USD, 30.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.23 | 1.1 |
| step4_backtest | 0.00 | 25.2 |
| step5_verdict | 0.47 | 1.8 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.61 | 1.5 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.55 | 0.9 |
