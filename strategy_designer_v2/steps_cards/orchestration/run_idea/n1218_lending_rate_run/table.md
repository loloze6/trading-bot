# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_expensive-leverage-fall-continues | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | not judged: the run serves no need | - | 7.a: 133-01.a1_leverage-cost-continuation-more-coins | 1.32 | 19.1 |
| 133-02_cheap-leverage-fall-rebounds | - | plan | mismatch | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.10 | 19.5 |
| 133-01.a1_leverage-cost-continuation-more-coins | 133-01_expensive-leverage-fall-continues | missing-components | - | - | - | - | - | 0.11 | 0.6 |

## Consumption
3 ideas, 2.53 USD, 39.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.57 | 3.1 |
| step4_backtest | 0.00 | 30.9 |
| step5_verdict | 0.70 | 2.5 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.61 | 1.1 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.66 | 1.2 |
