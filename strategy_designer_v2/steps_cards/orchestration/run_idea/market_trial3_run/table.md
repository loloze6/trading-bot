# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 134-01_hourly-leaders-among-coins-stay-ahead | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | not judged: the run serves no need | - | 7.a: no ideas: The plan needs at least 100 cases on 30 days, but at the stated level (a 24-hour mean place in the top or bottom fifth, measured hour by hour) the available hourly data gave 1 case on 10 coins and 18 windows and could give only about 2 to 5 on all 19 coins and all folds, because the hourly place reverses each hour and its daily mean never strays that far. Any other bar size would no longer measure the place hour by hour, so it would be a different idea.; 7.g: 134-01.g1_rising-market-daily-leaders-continue | 1.69 | 40.1 |

## Consumption
1 ideas, 1.69 USD, 40.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.21 | 1.3 |
| step4_backtest | 0.00 | 35.0 |
| step5_verdict | 0.20 | 0.7 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.g | 0.61 | 1.3 |
| step7_7.a | 0.68 | 1.6 |
