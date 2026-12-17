# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_large-trade-move-continues | - | plan | no effect (-1.27) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_crowd-selloff-rebounds-two-days, 133-01.c2_choppy-crowd-selloff-rebounds, 133-01.c3_crowd-rally-continues-next-day | 0.89 | 12.9 |
| 133-02_sustained-large-trades-extend-move | - | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-03_small-trade-burst-move-reverts | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01.c1_crowd-selloff-rebounds-two-days | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01.c2_choppy-crowd-selloff-rebounds | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-01.c3_crowd-rally-continues-next-day | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.09 | 0.4 |

## Consumption
6 ideas, 1.33 USD, 14.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.56 | 2.4 |
| step4_backtest | 0.00 | 10.4 |
| step5_verdict | 0.20 | 0.7 |
| step6_check | 0.00 | 0.0 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 0.57 | 1.2 |
