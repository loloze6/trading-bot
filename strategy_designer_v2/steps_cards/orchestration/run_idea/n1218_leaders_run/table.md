# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_laggard-catches-up-rising-leaders | - | missing-components | - | - | - | - | - | 0.13 | 0.7 |
| 133-02_laggard-catches-up-falling-leaders | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-03_laggard-keeps-lagging-rising-leaders | - | plan | no effect (+0.26) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_holdout-follows-falling-leaders, 133-03.c2_laggard-lags-in-agitation | 0.84 | 5.7 |
| 133-04_holdout-keeps-leading-falling-leaders | - | missing-components | - | - | - | - | - | 0.07 | 0.2 |
| 133-03.c1_holdout-follows-falling-leaders | 133-03_laggard-keeps-lagging-rising-leaders | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-03.c2_laggard-lags-in-agitation | 133-03_laggard-keeps-lagging-rising-leaders | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.g: 0 ideas, 1 discoveries (2 explorations) | 0.81 | 6.4 |
| 134-01_agitated-market-rise-carries-coin | - | missing-components | - | - | - | - | - | 0.10 | 0.4 |
| 134-02_agitated-broad-rise-carries-coin | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 134-03_agitated-rally-lifts-laggard | - | missing-components | - | - | - | - | - | 0.12 | 0.6 |

## Consumption
9 ideas, 2.30 USD, 14.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.99 | 4.8 |
| step4_backtest | 0.00 | 5.7 |
| step5_verdict | 0.43 | 1.5 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.43 | 1.2 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.c | 0.46 | 1.6 |
