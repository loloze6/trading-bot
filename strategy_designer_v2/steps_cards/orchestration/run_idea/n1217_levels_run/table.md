# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_much-tested-low-gives-way | - | plan | inconclusive (+1.19) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1_tested-low-breaks-when-falling, 133-01.b2_tested-low-more-coins | 0.91 | 15.0 |
| 133-02_much-tested-high-gives-way | - | plan | no effect (-0.54) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_much-tested-low-gives-way-falling | 0.95 | 15.7 |
| 133-03_broken-tested-low-runs-down | - | plan | inconclusive (+1.96) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b1_broken-tested-low-more-coins, 133-03.b2_calm-broken-low-runs-down | 0.74 | 14.6 |

## Consumption
3 ideas, 2.59 USD, 45.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.34 | 1.7 |
| step4_backtest | 0.00 | 37.2 |
| step5_verdict | 0.71 | 2.8 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.61 | 1.5 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.93 | 1.8 |
