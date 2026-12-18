# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_laggard-catches-broad-rise | - | plan | no effect (-0.91) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_coins-follow-broad-common-moves, 133-01.c2_laggard-rises-in-agitated-uptrend, 133-01.c3_broad-falls-keep-going | 0.78 | 13.2 |
| 133-02_laggard-catches-broad-fall | - | plan | inconclusive (+1.97) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: no ideas: the theme's effect is not in the data. A coin that lagged a broad fall only moves with the market afterwards: it falls +0.23 % more than the market over 5 days, with t 0.56 (F1, F2). The larger the gap, the less it catches up (F3). No regime or subset holds the effect (F4, F5). More data would only sharpen the market's own move, not the laggard's catch-up. | 0.76 | 12.8 |
| 133-03_bottom-rank-in-rally-rises | - | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-04_top-rank-in-selloff-falls | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01.c1_coins-follow-broad-common-moves | 133-01_laggard-catches-broad-rise | plan | no effect (-0.47) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1.c1_broad-rises-carry-on, 133-01.c1.c2_laggards-follow-broad-moves; 7.g: no ideas: I read the market move, breadth, laggard gap, own 3- and 1-day moves, volatility, weekday and every regime cell, and no pattern stood out beyond what that many angles would produce by chance. The best cell, falling calm continuation, is about t 2, carried by one half of the windows, and near what the map's falling calm short books already hold. | 3.37 | 28.2 |
| 133-01.c2_laggard-rises-in-agitated-uptrend | 133-01_laggard-catches-broad-rise | plan | mismatch | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.g: 133-01.c2.g1_breadth-graded-laggard-catch-up | 0.83 | 13.4 |
| 134-01_basket-momentum-lifts-every-coin | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 134-02_broad-rise-breadth-lifts-coin | - | missing-components | - | - | - | - | - | 0.07 | 0.2 |
| 133-01.c2.g1_breadth-graded-laggard-catch-up | 133-01.c2_laggard-rises-in-agitated-uptrend | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01.c3_broad-falls-keep-going | 133-01_laggard-catches-broad-rise | plan | no effect (-0.02) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c3.c1_broad-falls-continue-downtrend, 133-01.c3.c2_broad-moves-carry-each-coin, 133-01.c3.c3_uptrend-broad-fall-next-day-bounce; 7.g: no ideas: Across breadth, the market's scaled move, the coin's own move, the laggard gap, the regimes and the weekdays, nothing stands out from chance once that many angles are counted. The strongest reading is broad-fall continuation (F1), at t -1.74, and the laggard catch-up the brief claims shows nowhere, being weakest exactly for the coins that lagged most (F2). | 1.17 | 14.9 |

## Consumption
10 ideas, 7.31 USD, 84.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.98 | 4.3 |
| step4_backtest | 0.00 | 53.8 |
| step5_verdict | 1.02 | 3.2 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.34 | 3.6 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.b | 0.43 | 0.8 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.c | 3.54 | 17.8 |
