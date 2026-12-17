# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_much-tested-low-gives-way | - | plan | inconclusive (+1.19) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1_tested-low-breaks-when-falling, 133-01.b2_tested-low-more-coins | 0.91 | 15.0 |
| 133-02_much-tested-high-gives-way | - | plan | no effect (-0.54) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_much-tested-low-gives-way-falling | 0.95 | 15.7 |
| 133-03_broken-tested-low-runs-down | - | plan | inconclusive (+1.96) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b1_broken-tested-low-more-coins, 133-03.b2_calm-broken-low-runs-down | 0.74 | 14.6 |
| 133-04_broken-tested-high-runs-up | - | plan | no effect (+0.78) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-04.c1_broken-tested-low-keeps-falling, 133-04.c2_fresh-high-break-runs-up; 7.g: 133-04.g1_calm-downtrend-low-break-continues | 1.27 | 16.2 |
| 133-01.b1_tested-low-breaks-when-falling | 133-01_much-tested-low-gives-way | plan | inconclusive (+1.05) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1.b1_fast-drop-through-tested-low, 133-01.b1.b2_tested-low-more-coins | 0.76 | 14.2 |
| 133-03.b1_broken-tested-low-more-coins | 133-03_broken-tested-low-runs-down | plan | inconclusive (+1.82) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b1.b1_broken-tested-low-more-coins, 133-03.b1.b2_broken-tested-low-ten-days, 133-03.b1.b3_calm-broken-tested-low | 0.57 | 13.5 |

## Consumption
6 ideas, 5.18 USD, 89.2 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.70 | 3.6 |
| step4_backtest | 0.00 | 72.0 |
| step5_verdict | 1.44 | 5.8 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.42 | 1.2 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 1.04 | 2.7 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 1.58 | 3.5 |
