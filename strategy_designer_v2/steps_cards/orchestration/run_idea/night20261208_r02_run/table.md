# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-01_smooth-rise-keeps-rising | - | missing-components | - | - | - | - | 0.11 | 0.6 |
| 114-02_smooth-slide-keeps-falling | - | missing-components | - | - | - | - | 0.09 | 0.4 |
| 114-03_many-up-days-continue | - | plan | no effect (-0.51) | not profitable enough (failed: Calmar) | - | 7.c: 114-03.c1_steady-slide-keeps-falling, 114-03.c2_smooth-path-carries-one-week | 0.70 | 12.0 |
| 114-04_many-down-days-continue | - | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. The positive mean is one coin (F1), and smooth falls continue no more than jumpy ones of the same size, slightly less (F2, F3), with no grading on the mirror side (F6) or in the falling regime (F5). That is the brief's own stated way of being wrong, so no amended or larger-data version is worth testing. | 0.85 | 11.9 |
| 114-05_jumpy-rise-gives-back | - | plan | no effect (-0.72) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-05.c1_calm-jumpy-rise-gives-back, 114-05.c2_calm-jumpy-fall-continues | 0.69 | 11.6 |
| 114-06_jumpy-fall-rebounds | - | plan | no effect (-1.18) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 114-06.c1_steady-deep-fall-continues; 7.g: no ideas: Over about 40 cuts (the forecast, path efficiency at four lengths and two horizons, regimes, volatility, large daily moves, weekdays, the book's best and worst days), the only pattern near significance is the 14-day efficiency's 7-day continuation (F3). It fades in the later windows, is not graded robustly, and does not separate smooth from jumpy moves of the same size (F2), so nothing stands out from chance. | 1.29 | 12.7 |
| 114-03.c1_steady-slide-keeps-falling | 114-03_many-up-days-continue | plan | no effect (+0.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-03.c1.c1_deep-agitated-falls-continue, 114-03.c1.c2_jumpy-agitated-falls-continue; 7.g: no ideas: About fifty cells were examined across five angles: smoothness by side and regime, 28-day and 7-day return quintiles, one-day shocks by volatility, weekday, and the book by trend. The best cells reached t 2 to 3 on 19 to 37 cases. The only graded pattern, the rebound after large falls in agitated markets (F2, F3), repeats the falling-agitated and choppy-agitated rebound ideas the regime map already holds. Nothing else stands out above what that many looks produce by chance, and the brief's smooth-slide effect is absent (F1). | 1.10 | 11.2 |
| 114-05.c1_calm-jumpy-rise-gives-back | 114-05_jumpy-rise-gives-back | plan | no effect (-0.51) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-05.c1.c1_agitated-jumpy-rise-continues, 114-05.c1.c2_calm-jumpy-rise-28-day-giveback; 7.g: no ideas: Across about 80 tests, no pattern holds across horizons once the number of tests and the clustering of coins on the same day are counted. The angles were the theme's smoothness and top-day share, 1-day and 5-day returns, close position, volatility level, regime, weekday, and the book's gain split. The only clear result (F2) repeats the rising-market continuation the regime map already holds. | 1.17 | 12.2 |
| 114-06.c1_steady-deep-fall-continues | 114-06_jumpy-fall-rebounds | plan | inconclusive (+1.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-06.c1.b1_steady-deep-fall-more-coins, 114-06.c1.b2_steady-pullback-continues-briefly; 7.g: no ideas: The smoothness effect the brief claims is not in these bars in either direction (F1, F2), and the only patterns that stand out (the falling calm relief fade, the falling agitated rebound) are already held on the regime map (F3, F4). The rest, across volatility, recent-return, regime-by-depth and yearly angles, cannot be told from chance (F6). | 4.62 | 26.1 |
| 114-06.c1.b1_steady-deep-fall-more-coins | 114-06.c1_steady-deep-fall-continues | plan | no effect (-0.77) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-06.c1.b1.c1_calm-steady-slide-continues, 114-06.c1.b1.c2_agitated-deep-fall-rebounds; 7.g: 114-06.c1.b1.g1_choppy-market-fall-continues | 1.40 | 12.9 |

## Consumption
10 ideas, 12.02 USD, 111.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.07 | 5.0 |
| step4_backtest | 0.00 | 73.7 |
| step5_verdict | 1.52 | 4.5 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 2.56 | 5.9 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.b | 4.30 | 15.6 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.c | 2.57 | 6.3 |
