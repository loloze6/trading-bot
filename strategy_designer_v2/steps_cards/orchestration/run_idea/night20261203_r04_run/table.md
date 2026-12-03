# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 096-01_close-near-mean-from-below | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.a: no ideas: The idea could not be observed because the config's short-only cap zeroes its graded component, which leaves 0 stronger-half cases; the data is not the cause. The plan needs 30 cases per half (60 in total) and the data already gave 1,146 grid cases on 12 coins. More coins, folds or another bar size (of the brief's coins only BTC, ADA, XMR, AAVE, DOGE, XRP, INJ and LTC are available) would still give 0 stronger-half cases until step 3 rebuilds the forecast so that closeness to the mean grades the short. | 0.88 | 8.6 |
| 060-02_falling-calm-low-to-close-fade | - | plan | no effect (-0.15) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 060-02.c1_close-location-next-day-fade | 0.67 | 8.6 |
| 086-02_down-up-volume-ratio-drift | - | plan | no effect (+1.11) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 086-02.c1_heavy-up-day-volume-fails, 086-02.c2_up-volume-skew-ten-day-fall | 0.64 | 8.8 |
| 032-02.b1_calm-fall-depth-more-coins | 032-02_calm-fall-below-high-continues | plan | inconclusive (-1.80) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. With all available coins and folds already used, the depth effect disappears within each coin (F3), is not graded across quintiles (F2), changes sign between coins (F4), and is no stronger in falling calm than in other calm regimes (F5). No narrower case or horizon shows it clearly (F6).; 7.g: 032-02.b1.g1_aged-calm-decline-continues | 1.06 | 9.7 |
| 040-01.b1_calm-downtrend-falls-more-coins | 040-01_falling-calm-scaled-fall-continuation | plan | no effect (+0.15) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 040-01.b1.c1_calm-downtrend-falls-five-days; 7.g: no ideas: In falling calm markets, every angle I examined was flat or failed once the cases of one day were taken together and the years were split. That covers the scaled fall, the day's shape, width, volume, swing, drawdown, regime age, weekday, year and coin, so no pattern stands out enough to propose; the best candidate, regime age, has a day-clustered t of 1.62 and reverses in three of eight windows. | 1.02 | 9.8 |
| 040-02.b1_calm-downtrend-falls-continue-all-coins | 040-02_falling-calm-range-scaled-continuation | plan | no effect (+0.15) | not profitable enough (failed: Calmar) | - | 7.c: 040-02.b1.c1_calm-downtrend-falls-five-days; 7.g: no ideas: Across about fifteen bar measures, four horizons, the regime's age, weekdays, years, coins and the book's extreme days, no pattern in falling calm short cases reaches a t that stands out from the many angles tried: the best are t 2.17 for regime age, which falls to 1.51 once spells cut by their window's start are removed, and t 1.88 for drawdown depth. Each case's move is also small against the 0.32 % cost of a trade. | 1.18 | 9.8 |
| 050-01.b1_calm-downtrend-fall-continuation-more-coins | 050-01_falling-calm-scaled-week-fall-continuation | plan | inconclusive (+1.14) | not profitable enough (failed: Calmar) | - | 7.b: 050-01.b1.b1_large-calm-downtrend-falls-continue; 7.g: no ideas: I examined 10 bar features in quintiles at 3 and 7 days, weekday, coin, window, and graded slopes split by period and by coin, which is about 35 angles. No pattern in falling calm shorts reaches a t that stands out at that number of looks. The best one, the regime's age (F3), is t 1.62 overall and holds in only one half of the windows. It would also largely repeat the calm-decline-depth and long-run-break shorts the map already holds in falling calm. | 1.07 | 9.6 |
| 050-01.b1.b1_large-calm-downtrend-falls-continue | 050-01.b1_calm-downtrend-fall-continuation-more-coins | plan | inconclusive (+1.49) | not profitable enough (failed: Calmar) | - | 7.b: 050-01.b1.b1.b1_calm-downtrend-falls-more-coins; 7.g: 050-01.b1.b1.g1_calm-downtrend-sharp-fall-continuation | 0.91 | 9.7 |
| 096-02_rally-share-of-gap-fades | - | plan | no effect (+1.35) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-02.c1_weak-rally-keeps-falling, 096-02.c2_calm-decline-momentum-continues | 1.82 | 10.1 |
| 096-03_close-near-holders-cost | - | plan | no effect (-0.72) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-03.c1_deep-below-cost-keeps-falling, 096-03.c2_deep-below-rally-fades; 7.g: no ideas: Nothing stood out from chance in falling calm markets for shorts. The tested VWAP closeness has no grading (F1), the one candidate pattern vanishes on other grid offsets and horizons and sits in a single stretch of years (F2, F3), and no other angle passes the bar that this many looks require (F5). | 1.08 | 9.9 |
| 032-02.g1_calm-decline-fourteen-day-continuation | 032-02_calm-fall-below-high-continues | plan | no effect (+0.79) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 032-02.g1.c1_calm-decline-three-day-continuation, 032-02.g1.c2_aged-calm-decline-keeps-falling; 7.g: 032-02.g1.g1_calm-decline-down-day-persistence | 1.03 | 10.4 |
| 040-02.g1_calm-downtrend-falls-persist | 040-02_falling-calm-range-scaled-continuation | plan | no effect (+0.15) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 040-02.g1.c1_swing-scaled-falls-continue-five-days; 7.g: no ideas: In falling calm markets, neither the scaled fall (F2) nor any of the 12 other angles grades what follows (F4, F5). The best candidate, the count of down days (F3), reaches a Welch t of 2.47 among 13 angles, under a multiple-testing bar near 2.9, and the book's gain sits in two windows (F1), so no pattern stands out enough to support an idea. | 1.04 | 9.9 |

## Consumption
12 ideas, 12.39 USD, 115.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.10 | 5.6 |
| step4_backtest | 0.00 | 80.0 |
| step5_verdict | 2.15 | 6.8 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 3.29 | 8.6 |
| step7_7.b | 0.96 | 2.6 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 3.31 | 9.2 |
| step7_7.a | 0.58 | 1.3 |
