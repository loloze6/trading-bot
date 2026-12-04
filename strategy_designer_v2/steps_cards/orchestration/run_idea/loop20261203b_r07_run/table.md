# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 103-02.b2_low-close-rebound-more-coins | 103-02_down-day-low-close-rebound | plan | inconclusive (+1.33) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 103-02.b2.b1_scaled-fall-next-day-rebound; 7.g: 103-02.b2.g2_scaled-fall-pinned-low-rebound | 1.41 | 10.8 |
| 106-01.b2_deep-down-day-rebound | 106-01_down-day-range-bottom-rebound | plan | confirmed (+2.12) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.d: 106-01.b2.d1_unusual-fall-ten-day-rebound, 106-01.b2.d2_capitulation-down-day-rebound, 106-01.b2.d3_recent-deep-fall-holding; 7.g: 106-01.b2.g1_down-day-ten-day-range-floor, 106-01.b2.g2_scaled-fall-two-day-rebound | 1.62 | 11.1 |
| 106-01.b2.d1_unusual-fall-ten-day-rebound | 106-01.b2_deep-down-day-rebound | plan | not observable (+2.50) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.a: 106-01.b2.d1.a1_unusual-fall-rebound-all-coins | 0.74 | 8.6 |
| 106-01.b2.d2_capitulation-down-day-rebound | 106-01.b2_deep-down-day-rebound | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 106-01.b2.d2.b1_capitulation-rebound-more-coins | 0.54 | 8.7 |
| 106-01.b2.g1_down-day-ten-day-range-floor | 106-01.b2_deep-down-day-rebound | plan | inconclusive (+1.17) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 106-01.b2.g1.b1_range-floor-all-coins; 7.g: no ideas: Across the range lengths (5 to 30 days), the horizons (1 to 5 days), the down-versus-up split, years, coins, weekdays, volatility, range width and day-close position, no pattern beyond the tested one's weak grading clears chance (the best is t 1.98 for a 5-day range at 1 day, falling under 2 at other horizons), and the one strong bucket (a low close in the day's range) is ungraded and is already held on the regime map. | 0.91 | 10.2 |
| 107-01_light-retest-heavy-low-shrink | - | plan | not observable (+0.51) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.a: 107-01.a1_light-retest-hourly-all-coins, 107-01.a2_light-retest-daily-all-coins | 1.68 | 10.0 |
| 107-02_retest-volume-below-average-rebound | - | plan | not observable (-1.27) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | 7.a: 107-02.a1_light-retest-hourly-all-coins | 0.77 | 9.8 |
| 107-03_heavy-flush-low-retest-rebound | - | plan | not observable (-0.53) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.a: 107-03.a1_heavy-flush-retest-all-coins; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.14 | 10.9 |
| 106-01.b2.d3_recent-deep-fall-holding | 106-01.b2_deep-down-day-rebound | plan | no effect (+0.01) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.c: 106-01.b2.d3.c1_down-day-size-three-day-rebound, 106-01.b2.d3.c2_range-floor-down-day-three-day-rebound; 7.g: 106-01.b2.d3.g1_down-day-depth-short-rebound | 1.14 | 9.8 |
| 106-01.b2.g2_scaled-fall-two-day-rebound | 106-01.b2_deep-down-day-rebound | plan | confirmed (+2.39) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.d: 106-01.b2.g2.d1_scaled-fall-extending-slide, 106-01.b2.g2.d2_day-and-slide-depth-rebound | 0.87 | 9.8 |
| 106-01.b2.g2.d1_scaled-fall-extending-slide | 106-01.b2.g2_scaled-fall-two-day-rebound | plan | no effect (+0.80) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 106-01.b2.g2.d1.c1_scaled-down-day-two-day-rebound, 106-01.b2.g2.d1.c2_scaled-down-day-next-day-rebound, 106-01.b2.g2.d1.c3_down-day-range-floor-rebound | 0.71 | 9.2 |
| 106-01.b2.g2.d2_day-and-slide-depth-rebound | 106-01.b2.g2_scaled-fall-two-day-rebound | plan | confirmed (+2.58) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.d: 106-01.b2.g2.d2.d1_outsized-fall-short-rebound, 106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound, 106-01.b2.g2.d2.d3_outsized-fall-next-day-rebound | 0.75 | 10.5 |
| 106-01.b2.g2.d2.d1_outsized-fall-short-rebound | 106-01.b2.g2.d2_day-and-slide-depth-rebound | plan | inconclusive (+1.96) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.b: 106-01.b2.g2.d2.d1.b1_outsized-fall-rebound-more-coins | 0.66 | 9.0 |
| 106-01.b2.g2.d2.d2_range-floor-outsized-fall-rebound | 106-01.b2.g2.d2_day-and-slide-depth-rebound | plan | no effect (+0.25) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 106-01.b2.g2.d2.d2.c1_outsized-fall-next-day-rebound, 106-01.b2.g2.d2.d2.c2_down-day-range-floor-next-day | 0.76 | 10.0 |
| 108-01_chop-twenty-day-gain-continues | - | plan | no effect (+0.92) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.c: 108-01.c1_chop-forty-day-strength-carries, 108-01.c2_chop-strength-pullback-rebounds; 7.g: 108-01.g1_chop-strength-ten-day-carry | 1.20 | 10.5 |
| 108-02_chop-range-top-close-continues | - | plan | no effect (-0.78) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 108-02.c1_agitated-chop-strength-dip-continues, 108-02.c2_range-top-pullback-resumes-rising; 7.g: 108-02.g1_agitated-chop-monthly-return-carries | 1.40 | 11.7 |
| 108-03_chop-gain-at-high-continues | - | plan | no effect (+0.99) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 108-03.c1_chop-gain-above-usual-carries, 108-03.c2_chop-gain-pullback-carries; 7.g: 108-03.g1_agitated-chop-sharp-fall-rebound | 1.10 | 10.4 |
| 109-01_chop-closing-range-position-rises | - | plan | no effect (+0.74) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.c: 109-01.c1_chop-swing-scaled-month-gain, 109-01.c2_chop-swing-scaled-month-high-distance, 109-01.c3_chop-range-position-three-days; 7.g: no ideas: The one pattern that stands out (F3, a weak or low-closing day rebounding in choppy agitated markets on the long side) only reaches t of about 2.5 to 2.8 after some 60 angles. The regime map already holds it as 077-03.d1 "choppy agitated low close rebound", 077-01 and 076-02.b1. Nothing else I looked at (range position, 5- and 20-day returns, volatility, range width, weekday, year, window, position vs no position) stands apart from chance. | 1.08 | 11.3 |
| 109-02_chop-few-closes-above-rises | - | plan | no effect (+0.28) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 109-02.c1_chop-dip-near-month-high, 109-02.c2_chop-one-day-dip-below-high; 7.g: no ideas: In choppy agitated long, the only grader near t 2 is the 30-day return (F2). It is one of many features read and flips sign in three of six readable windows (F3); the month-high nearness theme shows no graded effect (F1, F4); and the remaining patterns are already held (F5, F6) or are noise (F7). | 2.33 | 10.5 |
| 109-03_chop-thin-volume-overhead-rises | - | missing-components | - | - | - | - | 0.06 | 0.2 |
| 109-04_chop-sustained-top-hold-rises | - | missing-components | - | - | - | - | 0.07 | 0.3 |
| 103-02.b1.d1_two-day-scaled-fall-rebound | 103-02.b1_scaled-sharp-fall-rebound | plan | inconclusive (+1.74) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 103-02.b1.d1.b1_two-day-scaled-fall-more-coins | 0.84 | 9.9 |
| 103-02.b1.d2_sharp-fall-after-slide-rebound | 103-02.b1_scaled-sharp-fall-rebound | plan | inconclusive (+1.09) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 103-02.b1.d2.b1_sharp-fall-rebound-all-coins | 0.53 | 9.5 |
| 103-02.b1.d3_convex-sharp-fall-rebound | 103-02.b1_scaled-sharp-fall-rebound | plan | inconclusive (+1.95) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.b: 103-02.b1.d3.b1_convex-fall-rebound-more-coins, 103-02.b1.d3.b2_deep-fall-three-day-rebound; 7.g: 103-02.b1.d3.g1_heavy-volume-sharp-fall-rebound | 0.94 | 10.4 |

## Consumption
24 ideas, 23.24 USD, 222.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 4.60 | 10.8 |
| step4_backtest | 0.00 | 162.3 |
| step5_verdict | 4.28 | 13.8 |
| step6_check | 0.00 | 0.7 |
| chart_files | 0.00 | 0.3 |
| step7_7.e | 0.00 | 0.2 |
| step7_7.c | 3.59 | 8.8 |
| step7_7.a | 1.44 | 3.7 |
| step7_7.d | 1.81 | 4.9 |
| step7_7.b | 2.39 | 5.4 |
| step7_7.g | 5.14 | 11.5 |
| similarity_check | 0.00 | 0.4 |
