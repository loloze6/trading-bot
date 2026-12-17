# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_large-trade-move-continues | - | plan | no effect (-1.27) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_crowd-selloff-rebounds-two-days, 133-01.c2_choppy-crowd-selloff-rebounds, 133-01.c3_crowd-rally-continues-next-day | 0.89 | 12.9 |
| 133-03_small-trade-burst-move-reverts | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01.c1_crowd-selloff-rebounds-two-days | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01.c2_choppy-crowd-selloff-rebounds | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-01.c3_crowd-rally-continues-next-day | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-02_sustained-large-trades-extend-move | - | plan | no effect (-0.44) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_crowd-driven-rises-keep-going, 133-02.c2_large-trade-moves-partly-reverse; 7.g: 133-02.g1_small-trade-moves-keep-going, 133-02.g2_crowd-burst-move-continues | 2.70 | 15.2 |
| 133-02.g1_small-trade-moves-keep-going | 133-02_sustained-large-trades-extend-move | missing-components | - | - | - | - | - | 0.09 | 0.3 |

## Consumption
7 ideas, 4.03 USD, 29.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.00 | 3.2 |
| step4_backtest | 0.00 | 21.0 |
| step5_verdict | 0.38 | 1.2 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.65 | 1.8 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 1.00 | 2.4 |
