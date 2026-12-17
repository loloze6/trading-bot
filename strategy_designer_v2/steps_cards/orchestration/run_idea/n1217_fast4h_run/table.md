# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_upper-sweep-reclaim-reversal | - | plan | no effect (-1.25) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_heavy-volume-upper-sweep-continues, 133-01.c2_light-volume-upper-sweep-fades, 133-01.c3_rising-market-lower-sweep-continues | 0.78 | 17.9 |

## Consumption
1 ideas, 0.78 USD, 17.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.10 | 0.4 |
| step4_backtest | 0.00 | 15.4 |
| step5_verdict | 0.21 | 0.7 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.47 | 1.3 |
