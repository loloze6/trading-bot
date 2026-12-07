# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 110-01_fast-recovery-speed-rise | - | missing-components | - | - | - | - | 0.14 | 0.9 |
| 110-02_recovery-completeness-graded-rise | - | plan | mismatch | not profitable enough (failed: Calmar) | - | - | 0.37 | 12.4 |
| 110-03_recovery-overshoot-graded-rise | - | plan | not observable (-4.68) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | 7.a: no ideas: The plan needs 30 distinct days with cases, but at the observed rates (1 per 1,834 rising agitated coin-days, 0.18 % at best) all 19 coins on all folds would give only about 5 to 16, and no other bar size adds calendar days.; 7.g: no ideas: In rising agitated markets the brief's situation, a sharp fall quickly won back, occurs too rarely to measure (4 to 7 cases) and its grading points the wrong way. I looked at fall size, recovery, 5- and 20-day returns, distance from the 20- and 60-day highs, range, close location, volatility, weekday and window. The only pattern near significance, nearness to the recent high (F5), is already held on the regime map, and nothing else stands out from chance. | 1.42 | 14.1 |
| 107-01.b1.b1_red-day-lower-shadow-rebound | 107-01.b1_lower-shadow-rebound-more-coins | plan | no effect (+0.18) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 107-01.b1.b1.c1_firm-close-shallow-dip, 107-01.b1.b1.c2_green-day-short-shadow; 7.g: no ideas: In rising agitated markets, no pattern among the 14 bar measures, the weekdays, the windows, the years or the coins stands out from chance once the number of angles is counted. The best candidates (a large green body, t 2.28; nearness to the 20-day high, t 1.99) are ungraded, below the bar for many tests, or already held on the regime map. The brief's lower-shadow effect is absent and, if anything, reversed (F1, F2). | 1.08 | 13.0 |
| 087-02.b2_scaled-rise-continues-five-days | 087-02_agitated-push-off-low-continues | plan | no effect (+0.97) | profitable enough | - | 7.c: 087-02.b2.c1_scaled-push-continues-three-days; 7.e: 087-02.b2.e1_scaled-push-next-day-continuation, 087-02.b2.e2_push-atop-strong-run-continues; 7.g: no ideas: After 13 situation measures, three horizons, weekday, year, coin, positions and trades, the only gradient (the raw scaled 3-day push, F1–F2) does not clear the bar for that many looks, is carried by 2017 and 2021 (F3), and is the tested idea itself; so no new pattern stands out from chance in rising agitated long cases. | 1.48 | 14.0 |
| 087-02.b2.e1_scaled-push-next-day-continuation | 087-02.b2_scaled-rise-continues-five-days | plan | inconclusive (+1.90) | not profitable enough (failed: Calmar) | - | 7.b: 087-02.b2.e1.b1_scaled-push-more-coins | 0.66 | 12.3 |
| 087-02.b2.e2_push-atop-strong-run-continues | 087-02.b2_scaled-rise-continues-five-days | plan | no effect (+0.95) | not profitable enough (failed: Calmar) | - | 7.c: 087-02.b2.e2.c1_agitated-rise-push-graded-continuation | 0.75 | 12.8 |
| 103-01.b2_wide-range-day-3-day-rise | 103-01_wide-range-day-rise | plan | inconclusive (+1.52) | not profitable enough (failed: Calmar) | - | 7.b: 103-01.b2.b1_wide-day-rise-more-coins, 103-01.b2.b2_widest-days-rise-three-days; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.09 | 13.9 |

## Consumption
8 ideas, 7.00 USD, 93.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.92 | 4.9 |
| step4_backtest | 0.00 | 72.9 |
| step5_verdict | 1.39 | 4.5 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.76 | 3.8 |
| step7_7.a | 0.49 | 1.0 |
| step7_7.e | 0.44 | 1.2 |
| step7_7.b | 0.78 | 1.7 |
| step7_7.c | 1.24 | 2.9 |
| step7_7.d | 0.00 | 0.1 |
