# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_long-lower-shadow-rise | - | missing-components | - | - | - | - | 0.06 | 0.3 |
| 102-02_close-far-above-low | - | plan | no effect (-0.16) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 102-02.c1_long-shadow-five-day-rise, 102-02.c2_shadow-after-up-move-rises | 0.71 | 9.2 |

## Consumption
2 ideas, 0.77 USD, 9.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.17 | 1.0 |
| step4_backtest | 0.00 | 6.8 |
| step5_verdict | 0.18 | 0.5 |
| step6_check | 0.00 | 0.0 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 0.43 | 1.2 |
