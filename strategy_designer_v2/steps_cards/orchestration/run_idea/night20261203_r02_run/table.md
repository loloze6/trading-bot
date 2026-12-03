# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 058-01_calm-range-top-drifts-down | - | plan | no effect (-0.22) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 058-01.c1_calm-range-lower-half-follow-through, 058-01.c2_calm-range-lower-half-slow-fall | 0.64 | 9.3 |
| 096-01_upper-shadow-against-swing-decline | - | plan | no effect (-0.53) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-01.c1_far-below-range-top-falls, 096-01.c2_choppy-calm-fall-continues | 0.69 | 9.2 |
| 096-02_close-below-high-decline | - | plan | no effect (+0.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-02.c1_low-range-close-keeps-falling, 096-02.c2_weak-coins-keep-sliding | 0.85 | 9.8 |
| 096-03_range-top-rejection-decline | - | missing-components | - | - | - | - | 0.10 | 0.6 |
| 058-02.g1_calm-range-bottom-keeps-falling | 058-02_calm-range-bottom-drifts-up | plan | no effect (+0.31) | not profitable enough (failed: Calmar) | - | 7.c: 058-02.g1.c1_calm-range-low-continues-down, 058-02.g1.c2_calm-long-range-slide; 7.g: 058-02.g1.g1_calm-chop-range-position-fall, 058-02.g1.g2_calm-chop-decline-continues | 1.04 | 10.4 |
| 067-01.g2_calm-chop-scaled-fall-continues | 067-01_choppy-strong-month-rise-continues | plan | inconclusive (+2.04) | not profitable enough (failed: Calmar) | - | 7.b: no ideas: After a falling month in a choppy calm market the coin does keep falling over the next week (F4), but the size of the fall does not grade the move that follows: the largest falls continue least (F2), the grading's sign depends on the grid (F3), and no other measure of the fall grades it steadily (F5). The idea's graded claim is not in the data, and no part of the data or other horizon shows it, so no amended graded idea on the theme is supported.; 7.g: no ideas: I looked at 11 angles plus weekday, coin and window. In choppy calm, the coins fell more than their usual drift on 70 cases (t 3.17), but that excess is not graded by any situation. The most graded angles, the distance below the 20-day high (rho −0.23, p 0.08) and day width (rho −0.21, p 0.15), do not stand out from chance after that many looks. | 1.05 | 10.3 |
| 072-04.g2_choppy-calm-deep-close-fall | 072-04_choppy-deep-close-multiday-fall | plan | no effect (+0.42) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 072-04.g2.c1_deep-calm-chop-close-five-days, 072-04.g2.c2_deep-calm-chop-close-ten-days; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.11 | 10.3 |

## Consumption
7 ideas, 5.47 USD, 59.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.57 | 2.9 |
| step4_backtest | 0.00 | 41.5 |
| step5_verdict | 1.14 | 3.9 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.15 | 3.4 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 0.40 | 1.3 |
| step7_7.c | 2.20 | 6.4 |
