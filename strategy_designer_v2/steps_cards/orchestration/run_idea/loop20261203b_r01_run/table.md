# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_lower-shadow-length-rebound | - | missing-components | - | - | - | - | 0.07 | 0.3 |
| 076-02_choppy-agitated-low-close-rebound | - | plan | inconclusive (+1.55) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 076-02.b1_wide-day-low-close-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.24 | 11.2 |
| 103-01_scaled-sharp-drop-rebound | - | plan | confirmed (+3.26) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.d: 103-01.d1_scaled-sharp-drop-three-day-rebound, 103-01.d2_sharp-drop-extending-decline-rebound; 7.g: 103-01.g1_three-day-scaled-fall-rebound, 103-01.g2_extended-slide-sharp-fall-rebound | 1.37 | 11.1 |
| 103-02_down-day-low-close-rebound | - | plan | inconclusive (+1.16) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 103-02.b1_scaled-sharp-fall-rebound, 103-02.b2_low-close-rebound-more-coins; 7.g: 103-02.g1_deep-scaled-fall-three-day-rebound, 103-02.g2_scaled-fall-depth-next-day-rebound | 1.10 | 11.4 |
| 103-01.d1_scaled-sharp-drop-three-day-rebound | 103-01_scaled-sharp-drop-rebound | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 103-01.d1.b1_scaled-sharp-drop-next-day-rebound, 103-01.d1.b2_three-day-rebound-more-coins; 7.g: 103-01.d1.g1_scaled-fall-next-day-rebound | 1.09 | 10.6 |
| 076-02.b1_wide-day-low-close-rebound | 076-02_choppy-agitated-low-close-rebound | missing-components | - | - | - | - | 0.09 | 0.5 |
| 103-02.b1_scaled-sharp-fall-rebound | 103-02_down-day-low-close-rebound | plan | confirmed (+2.04) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.d: 103-02.b1.d1_two-day-scaled-fall-rebound, 103-02.b1.d2_sharp-fall-after-slide-rebound, 103-02.b1.d3_convex-sharp-fall-rebound; 7.g: 103-02.b1.g1_wide-down-day-rebound | 1.17 | 11.4 |
| 103-01.d2_sharp-drop-extending-decline-rebound | 103-01_scaled-sharp-drop-rebound | missing-components | - | - | - | - | 0.09 | 0.5 |
| 102-02_intraday-fall-recovery-share | - | plan | no effect (-1.24) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 102-02.c1_unrecovered-sharp-fall-rebounds, 102-02.c2_open-to-close-fall-next-day-rebound | 0.77 | 9.9 |
| 102-03_range-low-sweep-reclaim | - | plan | no effect (-0.91) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 102-03.c1_low-close-next-day-rebound, 102-03.c2_range-scaled-fall-next-day-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 4.52 | 26.1 |

## Consumption
10 ideas, 11.51 USD, 92.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.05 | 5.4 |
| step4_backtest | 0.00 | 53.6 |
| step5_verdict | 1.33 | 4.4 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 1.18 | 2.9 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 4.11 | 15.8 |
| step7_7.g | 2.63 | 6.7 |
| step7_7.b | 1.21 | 3.4 |
| similarity_check | 0.00 | 0.2 |
