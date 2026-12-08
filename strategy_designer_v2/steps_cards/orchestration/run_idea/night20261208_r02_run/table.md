# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-01_smooth-rise-keeps-rising | - | missing-components | - | - | - | - | 0.11 | 0.6 |
| 114-02_smooth-slide-keeps-falling | - | missing-components | - | - | - | - | 0.09 | 0.4 |
| 114-03_many-up-days-continue | - | plan | no effect (-0.51) | not profitable enough (failed: Calmar) | - | 7.c: 114-03.c1_steady-slide-keeps-falling, 114-03.c2_smooth-path-carries-one-week | 0.70 | 12.0 |
| 114-04_many-down-days-continue | - | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. The positive mean is one coin (F1), and smooth falls continue no more than jumpy ones of the same size, slightly less (F2, F3), with no grading on the mirror side (F6) or in the falling regime (F5). That is the brief's own stated way of being wrong, so no amended or larger-data version is worth testing. | 0.85 | 11.9 |
| 114-05_jumpy-rise-gives-back | - | plan | no effect (-0.72) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-05.c1_calm-jumpy-rise-gives-back, 114-05.c2_calm-jumpy-fall-continues | 0.69 | 11.6 |

## Consumption
5 ideas, 2.43 USD, 36.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.50 | 2.4 |
| step4_backtest | 0.00 | 29.4 |
| step5_verdict | 0.56 | 1.6 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.b | 0.54 | 0.9 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.83 | 2.0 |
