# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 107-01_light-retest-heavy-low-shrink | - | missing-components | - | - | - | - | 0.07 | 0.3 |
| 107-02_retest-volume-below-average-rebound | - | missing-components | - | - | - | - | 0.08 | 0.3 |
| 107-03_heavy-flush-low-retest-rebound | - | missing-components | - | - | - | - | 0.08 | 0.3 |
| 103-02.b2_low-close-rebound-more-coins | 103-02_down-day-low-close-rebound | plan | inconclusive (+1.33) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 103-02.b2.b1_scaled-fall-next-day-rebound; 7.g: 103-02.b2.g2_scaled-fall-pinned-low-rebound | 1.41 | 10.8 |
| 106-01.b2_deep-down-day-rebound | 106-01_down-day-range-bottom-rebound | plan | confirmed (+2.12) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.d: 106-01.b2.d1_unusual-fall-ten-day-rebound, 106-01.b2.d2_capitulation-down-day-rebound, 106-01.b2.d3_recent-deep-fall-holding; 7.g: 106-01.b2.g1_down-day-ten-day-range-floor, 106-01.b2.g2_scaled-fall-two-day-rebound | 1.62 | 11.1 |
| 106-01.b2.d1_unusual-fall-ten-day-rebound | 106-01.b2_deep-down-day-rebound | plan | not observable (+2.50) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.a: 106-01.b2.d1.a1_unusual-fall-rebound-all-coins | 0.74 | 8.6 |
| 106-01.b2.d2_capitulation-down-day-rebound | 106-01.b2_deep-down-day-rebound | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 106-01.b2.d2.b1_capitulation-rebound-more-coins | 0.54 | 8.7 |
| 106-01.b2.d3_recent-deep-fall-holding | 106-01.b2_deep-down-day-rebound | missing-components | - | - | - | - | 0.06 | 0.2 |

## Consumption
8 ideas, 4.60 USD, 40.2 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.65 | 2.7 |
| step4_backtest | 0.00 | 28.0 |
| step5_verdict | 0.73 | 2.1 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.a | 0.47 | 0.9 |
| step7_7.d | 0.76 | 1.9 |
| step7_7.b | 0.76 | 1.6 |
| step7_7.g | 1.23 | 2.6 |
| similarity_check | 0.00 | 0.1 |
