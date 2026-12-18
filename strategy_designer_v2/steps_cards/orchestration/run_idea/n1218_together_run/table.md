# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_broad-fall-coin-rebounds | - | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-02_broad-rise-coin-pulls-back | - | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-03_lone-rise-continues | - | plan | no effect (-0.50) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_broad-rise-fades-in-chop, 133-03.c2_lone-rise-in-uptrend | 0.72 | 11.1 |
| 133-04_lone-fall-continues | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-03.c1_broad-rise-fades-in-chop | 133-03_lone-rise-continues | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-03.c2_lone-rise-in-uptrend | 133-03_lone-rise-continues | plan | no effect (+0.68) | not profitable enough (failed: Sharpe minus holding's Sharpe) | not judged: the run serves no need | - | 7.c: 133-03.c2.c1_broad-rise-reverts-in-chop; 7.g: no ideas: Over more than 60 groupings checked across breadth, direction, regime, agitation, volatility, weekday, relative strength and the book's extreme days, no pattern reached a day-clustered t of 2. The best were +1.65 and -1.78, which is about what chance gives across that many cuts, so no finding can support a new idea. | 1.18 | 12.2 |
| 133-03.c2.c1_broad-rise-reverts-in-chop | 133-03.c2_lone-rise-in-uptrend | missing-components | - | - | - | - | - | 0.09 | 0.3 |

## Consumption
7 ideas, 2.34 USD, 25.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.67 | 2.9 |
| step4_backtest | 0.00 | 17.6 |
| step5_verdict | 0.42 | 1.3 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.41 | 0.9 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 0.85 | 2.1 |
