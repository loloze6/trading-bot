# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 107-01_light-volume-fall-rebound | - | plan | no effect (+0.90) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 107-01.c1_deep-quiet-dip-quick-rebound | 0.69 | 9.5 |
| 107-02_deep-thin-fall-rebound | - | plan | no effect (+0.70) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 107-02.c1_dip-within-recent-advance; 7.g: no ideas: In choppy calm, neither the light-volume fall nor any other bar feature I examined (returns over 1 to 20 days, volume ratios, close location, range width, distance from the 20-day high and low, volatility level, weekday, window) gives a long-side effect that stands out from chance on 86 independent 5-day cases. The brief's effect is not in this data. | 1.03 | 9.8 |
| 103-01.g2.d1.e1_calm-chop-widening-two-day-lift | 103-01.g2.d1_wide-cluster-lift-after-gains | plan | inconclusive (+1.53) | profitable enough | - | 7.b: 103-01.g2.d1.e1.b1_calm-chop-widening-all-coins; 7.e: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift | 0.91 | 10.3 |
| 103-01.g2.d1.e2_widened-down-day-lift | 103-01.g2.d1_wide-cluster-lift-after-gains | plan | no effect (+0.79) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-01.g2.d1.e2.c1_calm-chop-deep-drop-lift, 103-01.g2.d1.e2.c2_wide-single-down-day-lift | 0.74 | 9.4 |
| 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift | 103-01.g2.d1.e1_calm-chop-widening-two-day-lift | plan | confirmed (+3.65) | not profitable enough (failed: Calmar) | - | 7.d: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift, 103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide | 0.73 | 10.3 |
| 103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide | 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift | plan | inconclusive (+1.50) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 103-01.g2.d1.e1.e1.d2.b1_wide-low-close-more-coins | 0.68 | 9.1 |
| 103-01.g1.b1_range-multiple-lift-more-coins | 103-01.g1_range-multiple-graded-lift | plan | no effect (+0.77) | not profitable enough (failed: Calmar) | - | 7.c: no ideas: In choppy calm markets the day's range against its usual swing shows no graded link to the next days' return at any horizon from 1 to 10 days, in any regime, on either direction of the day, or consistently across coins or years (F1–F7), so the theme's effect is not in the data.; 7.g: no ideas: Across 8 features, 5 grid offsets, coin, weekday, year and the book's extreme days, no pattern stood out from chance (n ≈ 86 cases). The only consistent one, nearness to the 20-day high (F4), is already held in choppy calm long by 035-01.b1 and 067-02.b1.b1.d3. | 1.07 | 10.5 |
| 103-01.g2.d1.b1_wide-cluster-more-coins | 103-01.g2.d1_wide-cluster-lift-after-gains | plan | inconclusive (+1.92) | profitable enough | - | 7.b: no ideas: The result is on the predicted side but short of the bar, the tested idea already uses every coin and fold available, and no part of the data shows the graded effect clearly (F1–F4): the rise does not grow with the width of the recent days at any horizon, coin, year, day side or strength of the 20-day gain, so the theme's effect is not in the data.; 7.e: 103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain; 7.g: no ideas: Across the forecast, the 20-day and 3-day returns, the day's direction and close location, the weekday, the grid offsets, the held positions and the trades on 120 choppy-calm cases from 4 coins, no pattern stood out from chance beyond what the tested idea already uses. The only t above 2 (F3) does not hold across grid offsets. | 1.26 | 10.8 |
| 103-01.g2.d1.b1.e1_calm-chop-pullback-after-gain | 103-01.g2.d1.b1_wide-cluster-more-coins | plan | no effect (+0.16) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-01.g2.d1.b1.e1.c1_calm-chop-range-top-continues, 103-01.g2.d1.b1.e1.c2_calm-chop-monthly-gain-persists; 7.g: no ideas: In choppy calm, long, none of the angles I tested stands out from chance. These were the day's width, its close location, 1- and 5-day moves, the 20-day return and range position, volume, swing level, weekday, the held positions and the windows, at 1, 3, 5 and 10 days. The only borderline sign (range position, t 1.98 at 5 days) is a continuation of nearness to the high, which the regime map already holds in choppy calm long (035-01.b1, 067-02.b1.b1.d3). | 1.09 | 10.7 |
| 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift | 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift | plan | confirmed (+2.58) | not profitable enough (failed: Calmar) | - | 7.d: 103-01.g2.d1.e1.e1.d1.d1_wide-low-close-after-rise, 103-01.g2.d1.e1.e1.d1.d2_wide-low-close-in-monthly-upswing; 7.g: no ideas: Every pattern that stands out here (narrow, quiet or high-closing days in choppy calm markets drift lower: F1, F2, F3) is a short-side effect, which this long-only research cannot use and the tested book already avoids by staying flat (F4). No long-side pattern beyond the tested wide, low-close idea, which the map already holds as "calm chop wide low close", passes the bar set by the more than 20 angles looked at (F5). | 2.31 | 11.4 |

## Consumption
10 ideas, 10.51 USD, 101.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.16 | 5.5 |
| step4_backtest | 0.00 | 73.7 |
| step5_verdict | 1.80 | 5.4 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 1.93 | 4.3 |
| step7_7.d | 0.90 | 2.6 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 0.84 | 2.1 |
| step7_7.e | 0.84 | 2.2 |
| step7_7.c | 2.05 | 5.1 |
| similarity_check | 0.00 | 0.2 |
