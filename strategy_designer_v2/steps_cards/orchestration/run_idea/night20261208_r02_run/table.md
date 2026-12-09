# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-03_many-up-days-continue | - | plan | no effect (-0.51) | not profitable enough (failed: Calmar) | - | 7.c: 114-03.c1_steady-slide-keeps-falling, 114-03.c2_smooth-path-carries-one-week | 0.70 | 12.0 |
| 114-04_many-down-days-continue | - | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. The positive mean is one coin (F1), and smooth falls continue no more than jumpy ones of the same size, slightly less (F2, F3), with no grading on the mirror side (F6) or in the falling regime (F5). That is the brief's own stated way of being wrong, so no amended or larger-data version is worth testing. | 0.85 | 11.9 |
| 114-05_jumpy-rise-gives-back | - | plan | no effect (-0.72) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-05.c1_calm-jumpy-rise-gives-back, 114-05.c2_calm-jumpy-fall-continues | 0.69 | 11.6 |
| 114-06_jumpy-fall-rebounds | - | plan | no effect (-1.18) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 114-06.c1_steady-deep-fall-continues; 7.g: no ideas: Over about 40 cuts (the forecast, path efficiency at four lengths and two horizons, regimes, volatility, large daily moves, weekdays, the book's best and worst days), the only pattern near significance is the 14-day efficiency's 7-day continuation (F3). It fades in the later windows, is not graded robustly, and does not separate smooth from jumpy moves of the same size (F2), so nothing stands out from chance. | 1.29 | 12.7 |
| 114-03.c1_steady-slide-keeps-falling | 114-03_many-up-days-continue | plan | no effect (+0.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-03.c1.c1_deep-agitated-falls-continue, 114-03.c1.c2_jumpy-agitated-falls-continue; 7.g: no ideas: About fifty cells were examined across five angles: smoothness by side and regime, 28-day and 7-day return quintiles, one-day shocks by volatility, weekday, and the book by trend. The best cells reached t 2 to 3 on 19 to 37 cases. The only graded pattern, the rebound after large falls in agitated markets (F2, F3), repeats the falling-agitated and choppy-agitated rebound ideas the regime map already holds. Nothing else stands out above what that many looks produce by chance, and the brief's smooth-slide effect is absent (F1). | 1.10 | 11.2 |
| 114-05.c1_calm-jumpy-rise-gives-back | 114-05_jumpy-rise-gives-back | plan | no effect (-0.51) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-05.c1.c1_agitated-jumpy-rise-continues, 114-05.c1.c2_calm-jumpy-rise-28-day-giveback; 7.g: no ideas: Across about 80 tests, no pattern holds across horizons once the number of tests and the clustering of coins on the same day are counted. The angles were the theme's smoothness and top-day share, 1-day and 5-day returns, close position, volatility level, regime, weekday, and the book's gain split. The only clear result (F2) repeats the rising-market continuation the regime map already holds. | 1.17 | 12.2 |
| 114-06.c1_steady-deep-fall-continues | 114-06_jumpy-fall-rebounds | plan | inconclusive (+1.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-06.c1.b1_steady-deep-fall-more-coins, 114-06.c1.b2_steady-pullback-continues-briefly; 7.g: no ideas: The smoothness effect the brief claims is not in these bars in either direction (F1, F2), and the only patterns that stand out (the falling calm relief fade, the falling agitated rebound) are already held on the regime map (F3, F4). The rest, across volatility, recent-return, regime-by-depth and yearly angles, cannot be told from chance (F6). | 4.62 | 26.1 |
| 114-06.c1.b1_steady-deep-fall-more-coins | 114-06.c1_steady-deep-fall-continues | plan | no effect (-0.77) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-06.c1.b1.c1_calm-steady-slide-continues, 114-06.c1.b1.c2_agitated-deep-fall-rebounds; 7.g: 114-06.c1.b1.g1_choppy-market-fall-continues | 1.40 | 12.9 |
| 114-01_smooth-rise-keeps-rising | - | plan | inconclusive (+1.77) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-01.b1_smooth-rise-more-coins | 2.03 | 11.9 |
| 114-02_smooth-slide-keeps-falling | - | plan | inconclusive (+1.10) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-02.b1_smooth-slide-more-coins; 7.g: 114-02.g1_choppy-market-slide-continues | 1.37 | 12.6 |
| 114-01.b1_smooth-rise-more-coins | 114-01_smooth-rise-keeps-rising | plan | inconclusive (+1.78) | profitable enough | - | 7.b: 114-01.b1.b1_smooth-rise-in-rising-markets; 7.e: 114-01.b1.e1_smooth-rise-five-day-continuation, 114-01.b1.e2_agitated-smooth-rise-continues, 114-01.b1.e3_smooth-decline-keeps-falling | 1.28 | 12.6 |
| 114-01.b1.e1_smooth-rise-five-day-continuation | 114-01.b1_smooth-rise-more-coins | plan | confirmed (+2.56) | profitable enough | - | - | 0.26 | 29.2 |
| 114-01.b1.e2_agitated-smooth-rise-continues | 114-01.b1_smooth-rise-more-coins | plan | no effect (+0.13) | profitable enough | - | 7.c: 114-01.b1.e2.c1_agitated-smooth-fall-continues, 114-01.b1.e2.c2_agitated-smooth-fall-month; 7.e: 114-01.b1.e2.e1_agitated-fall-keeps-falling, 114-01.b1.e2.e2_agitated-jumpy-rise-continues | 1.28 | 11.8 |
| 114-01.b1.e3_smooth-decline-keeps-falling | 114-01.b1_smooth-rise-more-coins | plan | no effect (+0.25) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-01.b1.e3.c1_choppy-fall-keeps-falling, 114-01.b1.e3.c2_smooth-slide-in-bear-continues, 114-01.b1.e3.c3_choppy-four-week-direction-carries | 0.67 | 11.0 |
| 114-01.b1.e2.e1_agitated-fall-keeps-falling | 114-01.b1.e2_agitated-smooth-rise-continues | plan | no effect (-0.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-01.b1.e2.e1.c1_agitated-rise-keeps-rising, 114-01.b1.e2.e1.c2_agitated-rise-one-week-carry | 0.67 | 10.9 |

## Consumption
15 ideas, 19.39 USD, 210.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.77 | 7.3 |
| step4_backtest | 0.00 | 137.5 |
| step5_verdict | 2.83 | 8.4 |
| step6_check | 0.00 | 0.6 |
| chart_files | 0.00 | 0.3 |
| step7_7.g | 3.17 | 7.3 |
| step7_7.e | 1.22 | 2.5 |
| step7_7.b | 5.61 | 18.6 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.c | 3.78 | 9.2 |
| common_record | 0.00 | 15.7 |
| similarity_check | 0.00 | 0.1 |
| portfolio_update | 0.00 | 3.1 |
