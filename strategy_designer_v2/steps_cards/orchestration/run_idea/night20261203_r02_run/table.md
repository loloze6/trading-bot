# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 058-01_calm-range-top-drifts-down | - | plan | no effect (-0.22) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 058-01.c1_calm-range-lower-half-follow-through, 058-01.c2_calm-range-lower-half-slow-fall | 0.64 | 9.3 |
| 096-01_upper-shadow-against-swing-decline | - | plan | no effect (-0.53) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-01.c1_far-below-range-top-falls, 096-01.c2_choppy-calm-fall-continues | 0.69 | 9.2 |
| 096-02_close-below-high-decline | - | plan | no effect (+0.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-02.c1_low-range-close-keeps-falling, 096-02.c2_weak-coins-keep-sliding | 0.85 | 9.8 |
| 096-03_range-top-rejection-decline | - | missing-components | - | - | - | - | 0.10 | 0.6 |
| 058-02.g1_calm-range-bottom-keeps-falling | 058-02_calm-range-bottom-drifts-up | plan | no effect (+0.31) | not profitable enough (failed: Calmar) | - | 7.c: 058-02.g1.c1_calm-range-low-continues-down, 058-02.g1.c2_calm-long-range-slide; 7.g: 058-02.g1.g1_calm-chop-range-position-fall, 058-02.g1.g2_calm-chop-decline-continues | 1.04 | 10.4 |

## Consumption
5 ideas, 3.32 USD, 39.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.42 | 2.2 |
| step4_backtest | 0.00 | 27.8 |
| step5_verdict | 0.75 | 2.5 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.37 | 1.2 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 1.78 | 5.1 |
