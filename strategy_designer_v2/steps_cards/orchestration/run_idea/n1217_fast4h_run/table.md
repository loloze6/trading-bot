# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_upper-sweep-reclaim-reversal | - | plan | no effect (-1.25) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_heavy-volume-upper-sweep-continues, 133-01.c2_light-volume-upper-sweep-fades, 133-01.c3_rising-market-lower-sweep-continues | 0.78 | 17.9 |
| 133-02_lower-sweep-reclaim-reversal | - | plan | no effect (-1.51) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_lower-sweep-reclaim-continues-down, 133-02.c2_heavy-volume-sweep-follow-through, 133-02.c3_rising-market-sweep-continuation | 0.76 | 18.1 |
| 133-03_heavy-volume-upper-sweep-reversal | - | plan | no effect (-2.57) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_heavy-volume-upper-sweep-continuation, 133-03.c2_deep-lower-sweep-continuation | 0.74 | 18.1 |

## Consumption
3 ideas, 2.28 USD, 54.2 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.32 | 1.4 |
| step4_backtest | 0.00 | 46.8 |
| step5_verdict | 0.61 | 1.9 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 1.36 | 3.4 |
