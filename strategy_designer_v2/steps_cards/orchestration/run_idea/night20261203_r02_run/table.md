# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 058-01_calm-range-top-drifts-down | - | plan | no effect (-0.22) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 058-01.c1_calm-range-lower-half-follow-through, 058-01.c2_calm-range-lower-half-slow-fall | 0.64 | 9.3 |
| 096-01_upper-shadow-against-swing-decline | - | plan | no effect (-0.53) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-01.c1_far-below-range-top-falls, 096-01.c2_choppy-calm-fall-continues | 0.69 | 9.2 |
| 096-02_close-below-high-decline | - | plan | no effect (+0.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-02.c1_low-range-close-keeps-falling, 096-02.c2_weak-coins-keep-sliding | 0.85 | 9.8 |
| 058-02.g1_calm-range-bottom-keeps-falling | 058-02_calm-range-bottom-drifts-up | plan | no effect (+0.31) | not profitable enough (failed: Calmar) | - | 7.c: 058-02.g1.c1_calm-range-low-continues-down, 058-02.g1.c2_calm-long-range-slide; 7.g: 058-02.g1.g1_calm-chop-range-position-fall, 058-02.g1.g2_calm-chop-decline-continues | 1.04 | 10.4 |
| 067-01.g2_calm-chop-scaled-fall-continues | 067-01_choppy-strong-month-rise-continues | plan | inconclusive (+2.04) | not profitable enough (failed: Calmar) | - | 7.b: no ideas: After a falling month in a choppy calm market the coin does keep falling over the next week (F4), but the size of the fall does not grade the move that follows: the largest falls continue least (F2), the grading's sign depends on the grid (F3), and no other measure of the fall grades it steadily (F5). The idea's graded claim is not in the data, and no part of the data or other horizon shows it, so no amended graded idea on the theme is supported.; 7.g: no ideas: I looked at 11 angles plus weekday, coin and window. In choppy calm, the coins fell more than their usual drift on 70 cases (t 3.17), but that excess is not graded by any situation. The most graded angles, the distance below the 20-day high (rho −0.23, p 0.08) and day width (rho −0.21, p 0.15), do not stand out from chance after that many looks. | 1.05 | 10.3 |
| 072-04.g2_choppy-calm-deep-close-fall | 072-04_choppy-deep-close-multiday-fall | plan | no effect (+0.42) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 072-04.g2.c1_deep-calm-chop-close-five-days, 072-04.g2.c2_deep-calm-chop-close-ten-days; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.11 | 10.3 |
| 097-01_high-close-up-day-fade | - | plan | no effect (+0.71) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 097-01.c1_big-rise-fades-in-chop, 097-01.c2_high-close-fades-in-chop; 7.g: 097-01.g1_choppy-calm-rise-size-fade, 097-01.g2_raw-close-height-fade | 1.10 | 10.6 |
| 063-02_choppy-calm-below-average-continues | - | plan | no effect (-0.80) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 063-02.c1_choppy-calm-slide-continues, 063-02.c2_choppy-calm-weak-drift-continues; 7.g: 063-02.g1_choppy-calm-low-range-fall, 063-02.g2_raw-stretch-below-average | 1.00 | 9.8 |
| 097-02_large-rise-strong-close-fade | - | plan | inconclusive (-0.46) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. The fade after strong up closes in choppy calm markets is positive in some windows and reverses across the full test (F1). It does not grow with the rise (F2), and it is weakest for the cleanest high closes (F4), so there is no graded effect left to amend the idea to.; 7.g: 097-02.g1_choppy-calm-high-close-fade, 097-02.g2_small-upper-shadow-fade | 1.18 | 11.2 |
| 096-03_range-top-rejection-decline | - | plan | no effect (-1.57) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-03.c1_upper-shadow-ten-day-decline, 096-03.c2_rejected-push-share-decline, 096-03.c3_failed-bounce-after-weak-week; 7.g: no ideas: In choppy calm, the range-top rejection was followed by a rise rather than a fall (F1). Shadow length did not grade the move (F2). Beyond the regime's own downward drift (F3), none of the roughly 30 situations, weekdays and shapes examined gave a graded short effect that stands out from chance (F4, F5). | 2.17 | 11.1 |
| 097-03_rise-times-close-height-fade | - | missing-components | - | - | - | - | 0.08 | 0.3 |
| 062-01.b1.b1_choppy-calm-falls-ten-days | 062-01.b1_choppy-calm-falls-all-coins | plan | inconclusive (+1.01) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.b: 062-01.b1.b1.b1_choppy-calm-long-falls-continue; 7.g: 062-01.b1.b1.g1_calm-choppy-month-fall-continues, 062-01.b1.b1.g2_calm-choppy-range-low-continues | 1.03 | 10.1 |
| 067-01.b1.g1.b2_choppy-calm-fall-continues | 067-01.b1.g1_choppy-agitated-month-fall-continues | plan | no effect (-1.79) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 067-01.b1.g1.b2.c1_rally-rolling-over-continues, 067-01.b1.g1.b2.c2_weak-week-keeps-falling; 7.g: 067-01.b1.g1.b2.g1_choppy-calm-range-low-fade | 1.08 | 9.9 |
| 062-01.b1.b1.b1_choppy-calm-long-falls-continue | 062-01.b1.b1_choppy-calm-falls-ten-days | plan | inconclusive (+1.51) | not profitable enough (failed: Calmar) | - | 7.b: 062-01.b1.b1.b1.b1_choppy-calm-falls-all-coins; 7.g: 062-01.b1.b1.b1.g1_choppy-calm-range-low-slide, 062-01.b1.b1.b1.g2_choppy-calm-depth-below-high | 1.04 | 10.1 |
| 066-01_choppy-calm-low-close-continues | - | plan | no effect (-0.82) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 066-01.c1_choppy-calm-high-close-fades, 066-01.c2_choppy-calm-sharp-fall-low-close, 066-01.c3_narrow-range-low-close-continues; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.06 | 10.1 |
| 098-01_choppy-calm-close-location-fade | - | plan | no effect (+0.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 098-01.c1_up-day-high-close-two-day-fade, 098-01.c2_close-location-fade-two-days; 7.g: 098-01.g1_calm-chop-up-day-fade, 098-01.g2_high-close-two-day-fade, 098-01.g3_stretched-high-close-fade | 1.47 | 10.9 |
| 099-01_depth-below-recent-high-continues | - | plan | no effect (-0.04) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 099-01.c1_depth-below-high-10-days, 099-01.c2_recent-slide-keeps-sliding; 7.g: no ideas: In choppy calm markets for short positions, only the idea's own depth effect (F3, already refuted by the full test) and features that repeat it (F4) reached t near 2, which is not enough after 14 features and several groupings on 97 cases from 4 coins; no other pattern in the forecast, the bars, the weekdays, the windows or the book stood apart from chance. | 0.91 | 9.7 |

## Consumption
17 ideas, 17.48 USD, 163.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.43 | 7.3 |
| step4_backtest | 0.00 | 110.1 |
| step5_verdict | 3.15 | 10.5 |
| step6_check | 0.00 | 0.6 |
| chart_files | 0.00 | 0.3 |
| step7_7.g | 5.32 | 14.7 |
| step7_7.e | 0.00 | 0.2 |
| step7_7.d | 0.00 | 0.2 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.b | 1.41 | 4.3 |
| step7_7.c | 5.17 | 14.8 |
