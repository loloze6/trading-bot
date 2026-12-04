# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 107-01_long-lower-shadow-rebound | - | plan | inconclusive (+1.99) | not profitable enough (failed: Calmar) | - | 7.b: 107-01.b1_lower-shadow-rebound-more-coins | 0.63 | 9.3 |
| 102-02_pullback-share-toward-mean | - | missing-components | - | - | - | - | 0.06 | 0.2 |
| 107-02_shadow-share-of-range-rise | - | plan | inconclusive (+1.97) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 107-02.b1_shadow-share-more-coins | 0.48 | 8.6 |
| 107-03_shadow-trend-resumption-ten-days | - | plan | no effect (-1.61) | not profitable enough (failed: Calmar) | - | 7.c: 107-03.c1_shadow-within-fresh-run-up; 7.g: no ideas: The brief's lower-shadow effect is not in the data at any horizon (F1, F2), and the only pattern near significance, short-term continuation near the 20-day high (F4), does not stand out after the many angles read (F5); it also repeats ideas the regime map already holds in rising agitated long (034-01 nearness to high, 034-01.e1 breakout distance, 038-02 range scaled continuation, 103-02.d1.e2 twenty-day strength), so it is not a discovery. | 1.07 | 10.4 |
| 107-01.b1_lower-shadow-rebound-more-coins | 107-01_long-lower-shadow-rebound | plan | inconclusive (+1.99) | not profitable enough (failed: Calmar) | - | 7.b: 107-01.b1.b1_red-day-lower-shadow-rebound | 0.64 | 9.2 |
| 107-02.b1_shadow-share-more-coins | 107-02_shadow-share-of-range-rise | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: no ideas: The test already used every coin and fold available on daily bars, and the effect is too small to cover costs (F1). It is ungraded (F2), absent at other horizons and reversed at 10 days (F3), and not concentrated in any coin, period or day type the data can support (F4, F5). No amended idea on the theme is worth testing.; 7.g: no ideas: Across 11 bar and shadow measures, weekdays, years and the book in the rising agitated regime, no pattern stands out from chance (no slope t reaches 2), and the one near-miss, nearness to the 20-day high, is already held on the map. | 1.00 | 10.3 |
| 103-01.b1_wide-range-day-more-coins | 103-01_wide-range-day-rise | plan | no effect (+0.80) | not profitable enough (failed: Calmar) | - | 7.c: 103-01.b1.c1_wide-strong-close-day-continues, 103-01.b1.c2_wide-up-day-longer-rise; 7.g: no ideas: Across about fifteen angles, the closest to a pattern is a 5-day volatility-scaled rise continuing (F4). It does not stand out above chance for that many looks (t above 2 on one grid offset of five), and it repeats the rising-market scaled-continuation ideas the regime map already holds (038-02, 103-02.d1.e2). The wide-day theme itself is absent (F1, F2). | 1.04 | 10.2 |
| 104-01.b1_wide-three-day-range-more-coins | 104-01_wide-three-day-range-rise | plan | inconclusive (+1.45) | not profitable enough (failed: Calmar) | - | 7.b: 104-01.b1.b1_signed-three-day-range-stretch; 7.g: no ideas: I looked at 13 bar features at 3, 5 and 10 days across all grid offsets, plus weekdays, years, coins and the book's best and worst days. No pattern stood out from chance after that many angles: the best (F4, F5) are offset-dependent or already held by the map. The tested range stretch only scales exposure into both tails (F3) without grading the move (F1, F2). | 1.05 | 10.6 |
| 104-03.b1_wide-three-day-rise-continues | 104-03_wide-three-day-fall-rebound | plan | inconclusive (+1.33) | not profitable enough (failed: Calmar) | - | 7.b: 104-03.b1.b1_wide-up-stretch-more-coins; 7.g: no ideas: Across 13 situation measures, three horizons with five grid offsets, weekdays, windows, coins and the book's held and flat days, no pattern in rising agitated markets for long positions stood out from chance. The tested stretch showed no effect (F1, F2, F3), 3-day momentum stayed under t 2 and was not graded (F4), and the one consistent pattern, nearness to the 10-day high, is already held on the regime map (F5). | 1.02 | 10.5 |
| 104-04.b1_wide-three-day-rise-more-coins | 104-04_wide-three-day-rise-continues | plan | no effect (-0.29) | not profitable enough (failed: Calmar) | - | 7.c: 104-04.b1.c1_agitated-three-day-travel-continues, 104-04.b1.c2_wide-stretch-closed-high; 7.g: no ideas: Across the range, return, close-location, distance-to-high, volume, volatility, weekday, coin and window angles, no pattern in rising agitated markets is both outside what the map already holds and stable across sampling grids and windows. The one apparent signal, the 3-day return, changes sign with the grid offset and splits 5 to 5 across windows. | 1.05 | 10.9 |

## Consumption
10 ideas, 8.04 USD, 90.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.81 | 3.3 |
| step4_backtest | 0.00 | 66.8 |
| step5_verdict | 1.71 | 5.6 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 2.27 | 5.5 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.c | 1.21 | 3.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 2.05 | 5.0 |
