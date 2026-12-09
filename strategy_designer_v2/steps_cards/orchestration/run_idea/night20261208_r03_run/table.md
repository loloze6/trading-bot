# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-01_month-end-volume-lifts-start | - | plan | mismatch | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar, Trades per day) | - | - | 2.71 | 10.1 |
| 114-02_month-start-volume-lifts-price | - | plan | inconclusive (+1.27) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.b1_month-start-volume-more-coins, 114-02.b2_month-start-volume-three-day-lift; 7.g: 114-02.g1_rising-agitated-sharp-fall-rebound | 1.12 | 11.7 |
| 114-02.b1_month-start-volume-more-coins | 114-02_month-start-volume-lifts-price | plan | inconclusive (+1.52) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-02.b1.b1_heavy-month-end-volume-4-day-rise, 114-02.b1.b2_heavy-month-start-volume-5-day-hold | 0.74 | 10.6 |
| 114-02.b2_month-start-volume-three-day-lift | 114-02_month-start-volume-lifts-price | plan | inconclusive (+1.76) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.b2.b1_month-start-volume-lift-wider; 7.g: no ideas: Across the turn-of-month calendar, weekday, volume ratio, day-return × volume, volatility level, regime, regime × past return and year, no pattern stands out from chance beyond the many angles examined (F1 to F7), and the volume side of the brief points the wrong way (F2). | 1.22 | 11.5 |
| 114-02.b1.b1_heavy-month-end-volume-4-day-rise | 114-02.b1_month-start-volume-more-coins | plan | inconclusive (+1.20) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.b1.b1.b1_month-end-volume-more-coins; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.12 | 11.7 |

## Consumption
5 ideas, 6.91 USD, 55.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.98 | 3.1 |
| step4_backtest | 0.00 | 41.8 |
| step5_verdict | 0.97 | 3.0 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.21 | 2.8 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 1.75 | 4.5 |
