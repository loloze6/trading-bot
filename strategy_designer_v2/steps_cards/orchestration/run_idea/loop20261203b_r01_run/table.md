# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_lower-shadow-length-rebound | - | missing-components | - | - | - | - | 0.07 | 0.3 |
| 076-02_choppy-agitated-low-close-rebound | - | plan | inconclusive (+1.55) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 076-02.b1_wide-day-low-close-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.24 | 11.2 |
| 103-01_scaled-sharp-drop-rebound | - | plan | confirmed (+3.26) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.d: 103-01.d1_scaled-sharp-drop-three-day-rebound, 103-01.d2_sharp-drop-extending-decline-rebound; 7.g: 103-01.g1_three-day-scaled-fall-rebound, 103-01.g2_extended-slide-sharp-fall-rebound | 1.37 | 11.1 |
| 103-02_down-day-low-close-rebound | - | plan | inconclusive (+1.16) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 103-02.b1_scaled-sharp-fall-rebound, 103-02.b2_low-close-rebound-more-coins; 7.g: 103-02.g1_deep-scaled-fall-three-day-rebound, 103-02.g2_scaled-fall-depth-next-day-rebound | 1.10 | 11.4 |
| 103-01.d1_scaled-sharp-drop-three-day-rebound | 103-01_scaled-sharp-drop-rebound | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 103-01.d1.b1_scaled-sharp-drop-next-day-rebound, 103-01.d1.b2_three-day-rebound-more-coins; 7.g: 103-01.d1.g1_scaled-fall-next-day-rebound | 1.09 | 10.6 |
| 103-02.b1_scaled-sharp-fall-rebound | 103-02_down-day-low-close-rebound | plan | confirmed (+2.04) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.d: 103-02.b1.d1_two-day-scaled-fall-rebound, 103-02.b1.d2_sharp-fall-after-slide-rebound, 103-02.b1.d3_convex-sharp-fall-rebound; 7.g: 103-02.b1.g1_wide-down-day-rebound | 1.17 | 11.4 |
| 102-02_intraday-fall-recovery-share | - | plan | no effect (-1.24) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 102-02.c1_unrecovered-sharp-fall-rebounds, 102-02.c2_open-to-close-fall-next-day-rebound | 0.77 | 9.9 |
| 102-03_range-low-sweep-reclaim | - | plan | no effect (-0.91) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 102-03.c1_low-close-next-day-rebound, 102-03.c2_range-scaled-fall-next-day-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 4.52 | 26.1 |
| 104-01_up-day-no-dip-rise | - | plan | no effect (-0.24) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.c: no ideas: In choppy agitated markets the depth of an up day's early dip predicts nothing graded or consistent at any horizon from 1 to 10 days (F1, F2), and neither close location nor up days as a group give an effect on the theme (F3–F5), so the theme's effect is not in the data.; 7.g: no ideas: Across the dip, the close location, wicks, range, recent returns, volume, the weekday, the grid offsets and the book's days, the only steady pattern is the low-close rebound (F2), which is weak and already held in choppy agitated long; everything else changes sign with the grid or stands alone among many angles (F1, F3, F5). | 1.07 | 12.0 |
| 104-02_up-day-open-at-low | - | plan | inconclusive (+2.09) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.b: 104-02.b1_open-at-low-next-day-rise; 7.g: 0 ideas, 2 discoveries (3 explorations) | 1.45 | 11.9 |
| 105-01_range-bottom-close-rebound | - | plan | no effect (+0.96) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 105-01.c1_five-day-range-bottom-bounce, 105-01.c2_ten-day-range-bottom-rebound; 7.g: 0 ideas, 1 discoveries (3 explorations) | 1.26 | 11.0 |
| 106-01_down-day-range-bottom-rebound | - | plan | inconclusive (+1.00) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 106-01.b1_range-floor-rebound-more-coins, 106-01.b2_deep-down-day-rebound; 7.g: 106-01.g1_choppy-agitated-sharp-fall-next-day-rebound | 1.11 | 11.0 |
| 103-01.d2_sharp-drop-extending-decline-rebound | 103-01_scaled-sharp-drop-rebound | plan | no effect (+0.75) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 103-01.d2.c1_sharp-fall-next-day-rebound, 103-01.d2.c2_low-close-sharp-fall-rebound; 7.g: 103-01.d2.g1_extreme-scaled-fall-next-day-rebound, 103-01.d2.g2_scaled-fall-one-day-rebound | 1.20 | 11.4 |
| 076-02.b1_wide-day-low-close-rebound | 076-02_choppy-agitated-low-close-rebound | plan | confirmed (+2.81) | profitable enough | - | 7.g: 076-02.b1.g1_volatility-scaled-fall-rebound, 076-02.b1.g2_open-to-close-drop-rebound | 0.96 | 24.0 |
| 106-02_down-day-range-push-rebound | - | plan | no effect (+0.46) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 106-02.c1_range-position-continuation, 106-02.c2_down-day-closes-at-low; 7.g: no ideas: The only patterns that hold up across grids are the low-close and wide-down-day rebounds (F2, F4), which the regime map already holds in choppy agitated long. The tested fall-through-range grading (F1), the 3-day low-close effect (F3), the weekday effects (F5) and the other gradings (F6) cannot be told apart from chance across the many angles looked at. | 2.16 | 11.0 |
| 104-02.b1_open-at-low-next-day-rise | 104-02_up-day-open-at-low | plan | inconclusive (-2.18) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 104-02.b1.b1_open-at-low-next-day-more-coins; 7.g: no ideas: the brief's no-dip up-day effect lasts one day, cannot be told from the close location (F2, F3, F4), and its size of −0.11 % per case is far under the 0.27 % trade cost. The patterns that stand out in this regime are rebounds after wide or low-closing or sharp-falling days (F1, F5, F6). The regime map already holds these in choppy agitated long (076-02.b1 wide day low close rebound, 077-01.b1 width graded rebound, 077-03.d1 low close rebound), and the weekday, volume, 5- and 20-day return angles showed nothing beyond chance. | 1.40 | 12.0 |
| 106-01.b1_range-floor-rebound-more-coins | 106-01_down-day-range-bottom-rebound | plan | no effect (+1.00) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 106-01.b1.c1_sharp-fall-swing-scaled-rebound, 106-01.b1.c2_sharp-fall-five-day-rebound; 7.g: 106-01.b1.g1_swing-scaled-down-day-rebound, 106-01.b1.g2_down-day-size-rebound | 1.14 | 11.2 |

## Consumption
17 ideas, 23.06 USD, 207.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.22 | 12.0 |
| step4_backtest | 0.00 | 122.4 |
| step5_verdict | 3.11 | 10.5 |
| step6_check | 0.00 | 0.6 |
| chart_files | 0.00 | 0.3 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.d | 1.18 | 3.0 |
| step7_7.e | 0.00 | 0.2 |
| step7_7.c | 6.14 | 21.0 |
| step7_7.g | 7.00 | 17.4 |
| step7_7.b | 2.41 | 6.7 |
| similarity_check | 0.00 | 0.3 |
| common_record | 0.00 | 10.6 |
| portfolio_update | 0.00 | 2.3 |
