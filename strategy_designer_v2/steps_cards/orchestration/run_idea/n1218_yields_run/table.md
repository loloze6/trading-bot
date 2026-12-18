# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_two-year-yield-rise-fall | - | plan | no effect (+0.76) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_agitated-market-yield-shift-40-days | 2.06 | 8.6 |
| 133-02_two-year-yield-fall-rise | - | plan | no effect (+0.67) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_two-year-yield-fall-3-day, 133-02.c2_agitated-yield-fall-3-day, 133-02.c3_rising-market-yield-fall-3-day | 0.63 | 10.3 |
| 133-03_unpriced-yield-rise-catchup-fall | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | not judged: the run serves no need | - | 7.a: 133-03.a1_yield-rise-catch-up-all-coins | 1.07 | 15.7 |
| 133-04_unpriced-yield-fall-catchup-rise | - | plan | mismatch | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.g: no ideas: The yield signal grades nothing in either direction and the coins show no lagged response to it (F1, F2). The only cells near |t| 2.7 are a calm-regime shortfall that does not vary with the yield, or with anything else we measured that could grade it (F4). Falling calm short is already held by 8 strategies on the map. Across the many angles examined, no pattern is distinct enough to write as a graded idea. | 0.77 | 13.9 |
| 133-03.a1_yield-rise-catch-up-all-coins | 133-03_unpriced-yield-rise-catchup-fall | plan | not observable (+18.44) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | not judged: the run serves no need | - | 7.a: no ideas: The plan needs at least 20 distinct case days, but its situation (a 20-day rise of the 2-year yield of 0.46 points or more) occurred on 0 days in 2016 to 2021 and gave only 2 case days over all folds A to D and all 19 coins. No coins, periods or bar sizes available could give more than those 2 days, since the case days are set by the yield alone and the folds already cover every year of data.; 7.g: no ideas: The yield's 20-day change does not grade the coins' next 5, 10 or 20 days anywhere (F2, F4), and its one extreme-quintile effect flips sign by year (F3). The only graded bar pattern found is trend continuation already held by the portfolio (F5), and the rest stays within chance after about 30 angles: yield quintiles and slopes at 5, 10 and 20 days, regimes, scaled daily moves by decile, weekday, year and window (F6). | 1.08 | 14.7 |
| 133-01.c1_agitated-market-yield-shift-40-days | 133-01_two-year-yield-rise-fall | plan | no effect (+0.93) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1.c1_yield-rise-sinks-falling-coins, 133-01.c1.c2_falling-market-yield-shift-20-days; 7.g: no ideas: I looked at the 2-year and 10-year yield changes and the curve change at 5 to 40 days by trend and agitation, the coin's past return, its volatility level, weekdays, and the book by regime and window. No new pattern stood out from chance once the number of angles is counted: the best yield readings reach t 1.7 to 2.6 among about 120 cells. The only strong-looking pattern, the late-week gain, is already held. | 1.05 | 10.9 |

## Consumption
6 ideas, 6.66 USD, 74.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.97 | 3.3 |
| step4_backtest | 0.00 | 57.3 |
| step5_verdict | 1.49 | 5.1 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.24 | 3.1 |
| step7_7.a | 0.71 | 1.9 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 1.25 | 2.9 |
