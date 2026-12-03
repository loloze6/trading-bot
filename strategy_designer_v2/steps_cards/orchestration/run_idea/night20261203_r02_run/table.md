# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 058-01_calm-range-top-drifts-down | - | plan | no effect (-0.22) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 058-01.c1_calm-range-lower-half-follow-through, 058-01.c2_calm-range-lower-half-slow-fall | 0.64 | 9.3 |
| 096-01_upper-shadow-against-swing-decline | - | plan | no effect (-0.53) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-01.c1_far-below-range-top-falls, 096-01.c2_choppy-calm-fall-continues | 0.69 | 9.2 |

## Consumption
2 ideas, 1.33 USD, 18.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.15 | 0.8 |
| step4_backtest | 0.00 | 13.8 |
| step5_verdict | 0.38 | 1.3 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 0.80 | 2.4 |
