# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-01_month-end-volume-lifts-start | - | plan | mismatch | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar, Trades per day) | - | - | 2.71 | 10.1 |
| 114-02_month-start-volume-lifts-price | - | plan | inconclusive (+1.27) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.b1_month-start-volume-more-coins, 114-02.b2_month-start-volume-three-day-lift; 7.g: 114-02.g1_rising-agitated-sharp-fall-rebound | 1.12 | 11.7 |
| 114-02.b1_month-start-volume-more-coins | 114-02_month-start-volume-lifts-price | plan | inconclusive (+1.52) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-02.b1.b1_heavy-month-end-volume-4-day-rise, 114-02.b1.b2_heavy-month-start-volume-5-day-hold | 0.74 | 10.6 |

## Consumption
3 ideas, 4.57 USD, 32.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.78 | 2.2 |
| step4_backtest | 0.00 | 25.0 |
| step5_verdict | 0.60 | 1.9 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.39 | 0.9 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.80 | 2.1 |
