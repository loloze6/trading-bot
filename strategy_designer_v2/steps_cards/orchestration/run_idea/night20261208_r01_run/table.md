# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-01_young-fall-keeps-falling | - | plan | no effect (-0.61) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-01.c1_young-decline-bounces-given-back, 114-01.c2_young-declines-rebound | 0.86 | 10.5 |
| 114-02_young-fall-bounce-given-back | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 114-03_sharp-break-young-rebound | - | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.g: 114-03.g1_aged-downtrend-keeps-sliding, 114-03.g2_young-decline-bounce-continues | 0.89 | 11.7 |
| 115-01_choppy-deep-below-high-slides | - | plan | no effect (+0.48) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 115-01.c1_choppy-raw-depth-slides; 7.g: 115-01.g1_swing-scaled-choppy-depth-slide, 115-01.g2_calm-chop-depth-slide | 1.47 | 14.9 |

## Consumption
4 ideas, 3.32 USD, 37.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.45 | 2.4 |
| step4_backtest | 0.00 | 27.7 |
| step5_verdict | 0.62 | 2.0 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.03 | 2.3 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 1.22 | 2.8 |
