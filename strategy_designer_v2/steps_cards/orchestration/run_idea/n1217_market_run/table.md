# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_lag-market-day-rebounds | - | plan | no effect (+0.77) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_lag-rebounds-next-day, 133-01.c2_market-day-gives-back | 0.82 | 14.4 |
| 133-02_outrun-market-day-falls-back | - | plan | no effect (-0.81) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_market-down-day-rebounds | 0.67 | 14.2 |
| 133-03_rank-drop-day-rebounds | - | plan | no effect (-0.40) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_rank-jump-up-gives-back, 133-03.c2_choppy-top-place-fades, 133-03.c3_rank-collapse-keeps-falling | 1.91 | 14.2 |

## Consumption
3 ideas, 3.40 USD, 42.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.51 | 1.3 |
| step4_backtest | 0.00 | 36.0 |
| step5_verdict | 0.53 | 1.5 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.c | 1.35 | 3.4 |
