# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-02_pullback-share-toward-mean | - | missing-components | - | - | - | - | 0.06 | 0.3 |
| 087-02_agitated-push-off-low-continues | - | plan | inconclusive (+1.50) | not profitable enough (failed: Calmar) | - | 7.b: 087-02.b1_scaled-three-day-rise-continues, 087-02.b2_scaled-rise-continues-five-days, 087-02.b3_push-off-low-more-coins; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.38 | 11.9 |
| 103-01_wide-range-day-rise | - | plan | inconclusive (+1.29) | not profitable enough (failed: Calmar) | - | 7.b: 103-01.b1_wide-range-day-more-coins, 103-01.b2_wide-range-day-3-day-rise; 7.g: 103-01.g1_quiet-coin-in-agitated-uptrend | 1.03 | 13.0 |
| 104-01_wide-three-day-range-rise | - | plan | inconclusive (+1.23) | not profitable enough (failed: Calmar) | - | 7.b: 104-01.b1_wide-three-day-range-more-coins; 7.g: no ideas: Over 13 measures, 5 horizons, coins, windows and weekdays, the multi-day range shows no graded effect. The only pattern near t 2.4 (nearness to the 20-day high) is not clear of chance given the number of tests, flips on ETH, and is already held on the regime map for rising markets. | 0.95 | 11.9 |
| 103-02_range-over-return-swing-rise | - | plan | confirmed (+2.76) | not profitable enough (failed: Calmar) | - | 7.d: 103-02.d1_wide-day-in-intact-uptrend, 103-02.d2_wide-day-near-recent-high, 103-02.d3_wide-day-ten-day-hold; 7.g: no ideas: Over about ten angles on only 115 independent regime cases, nothing stood out from chance. The only pattern with t above 2 (closeness to the 20-day high, F4) is fragile across grid offsets and is already held in rising agitated long markets by 034-01 and its follow-ups. The direction-of-wide-day split (F3) is too weak (t 1.52) to propose. | 1.18 | 12.3 |
| 103-02.d1_wide-day-in-intact-uptrend | 103-02_range-over-return-swing-rise | plan | inconclusive (+1.38) | profitable enough | - | 7.b: 103-02.d1.b1_wide-day-uptrend-more-coins; 7.e: 103-02.d1.e1_wide-day-three-day-rise, 103-02.d1.e2_agitated-uptrend-twenty-day-strength | 1.05 | 11.6 |
| 103-02.d2_wide-day-near-recent-high | 103-02_range-over-return-swing-rise | plan | inconclusive (+1.76) | not profitable enough (failed: Calmar) | - | 7.b: 103-02.d2.b1_wide-day-near-high-more-coins, 103-02.d2.b2_wide-day-rises-three-days | 0.65 | 10.6 |
| 103-02.d3_wide-day-ten-day-hold | 103-02_range-over-return-swing-rise | plan | no effect (-0.29) | not profitable enough (failed: Calmar) | - | 7.c: 103-02.d3.c1_wide-day-three-day-rise, 103-02.d3.c2_ranked-wide-day-rebound | 0.70 | 10.2 |
| 103-02.d1.e1_wide-day-three-day-rise | 103-02.d1_wide-day-in-intact-uptrend | plan | confirmed (+2.80) | not profitable enough (failed: Calmar) | - | 7.d: 103-02.d1.e1.d1_wide-day-with-strong-momentum, 103-02.d1.e1.d2_wide-day-scaled-by-trend | 0.69 | 10.6 |
| 102-01_closeness-to-mean-in-swings | - | plan | no effect (+0.02) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 102-01.c1_shallow-pullbacks-rise-more, 102-01.c2_agitated-uptrend-momentum-continues; 7.g: no ideas: Across ten bar features, five grid offsets, coins, windows and weekdays in only 115 independent rising-agitated cases on three coins, nothing stood clearly apart from chance. The best candidate, a rising short-term volatility ratio (t 2.02), weakened at other grid offsets and failed on XMR and in w17. | 2.20 | 11.6 |
| 103-02.d1.e2_agitated-uptrend-twenty-day-strength | 103-02.d1_wide-day-in-intact-uptrend | plan | confirmed (+2.32) | profitable enough | - | - | 0.25 | 28.4 |
| 103-03_wide-down-day-rebound | - | plan | no effect (-0.28) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-03.c1_wide-up-day-continues, 103-03.c2_wide-day-high-close; 7.g: no ideas: The tested width grade, the forecast, the prior returns, close location, volatility, weekday, year, coin and window show no pattern beyond chance; the one candidate, nearness to the 20-day high, fails across grid offsets, coins and windows and repeats ideas the regime map already holds in rising agitated long. | 1.16 | 11.3 |
| 104-03_wide-three-day-fall-rebound | - | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 104-03.b1_wide-three-day-rise-continues; 7.g: 104-03.g1_wide-three-day-rise-continuation | 1.05 | 11.6 |
| 103-04_wide-day-low-close-rise | - | plan | no effect (-0.81) | not profitable enough (failed: Calmar) | - | 7.c: 103-04.c1_wide-up-day-continues, 103-04.c2_wide-high-close-day-continues; 7.g: no ideas: Across range width, close location, 1-, 5- and 20-day returns, distance to the 20-day high and low, volatility, volume, weekday, year and coin, nothing stood out after counting how many angles I looked at. The only p < 0.05 pattern (nearness to the 20-day high, F3) disappears on the other grid offsets and is already held in this regime, so the brief's wide-day effect is not in this data. | 1.08 | 11.3 |
| 104-04_wide-three-day-rise-continues | - | plan | inconclusive (+2.70) | not profitable enough (failed: Calmar) | - | 7.b: 104-04.b1_wide-three-day-rise-more-coins; 7.g: 104-04.g1_agitated-uptrend-volume-burst-continuation | 0.98 | 11.3 |
| 087-01.b1_scaled-burst-continues-more-coins | 087-01_agitated-rise-scaled-burst-continues | plan | no effect (+0.61) | profitable enough | - | 7.c: 087-01.b1.c1_scaled-push-continues-five-days; 7.e: 087-01.b1.e1_scaled-burst-five-day-continuation; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.68 | 13.1 |
| 103-02.d1.e1.d1_wide-day-with-strong-momentum | 103-02.d1.e1_wide-day-three-day-rise | plan | confirmed (+2.59) | not profitable enough (failed: Calmar) | - | 7.d: 103-02.d1.e1.d1.d1_wide-day-near-20-day-high, 103-02.d1.e1.d1.d2_wide-day-only-after-rise | 1.78 | 12.7 |
| 103-02.d1.e1.d2_wide-day-scaled-by-trend | 103-02.d1.e1_wide-day-three-day-rise | plan | inconclusive (+1.34) | not profitable enough (failed: Calmar) | - | 7.b: 103-02.d1.e1.d2.b1_wide-day-trend-more-coins | 0.57 | 10.4 |
| 104-02_three-day-range-over-swing-rise | - | plan | confirmed (+2.25) | not profitable enough (failed: Calmar) | - | 7.d: 104-02.d1_stretch-with-close-near-low, 104-02.d2_range-stretch-ten-day-rise; 7.g: no ideas: Across about nine variables, three horizons and every grid offset, on only 49 to 101 independent rising-agitated cases from three coins, no pattern stands out from chance. The few t near 2 (the 3-day return, nearness to the 20-day high) appear on one grid offset and vanish or turn negative on the others. | 1.32 | 14.6 |
| 104-02.d1_stretch-with-close-near-low | 104-02_three-day-range-over-swing-rise | plan | inconclusive (+1.99) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 104-02.d1.b1_stretch-near-low-more-coins; 7.g: no ideas: Across range width, close location, recent returns, distance from highs, volatility ratio, weekday, coin, window and grid offset, no pattern in the rising agitated long cases (115 grid cases) stood out from chance or kept its sign across grid offsets, so none supports a new idea. | 0.98 | 12.1 |
| 104-02.d2_range-stretch-ten-day-rise | 104-02_three-day-range-over-swing-rise | plan | no effect (+0.51) | not profitable enough (failed: Calmar) | - | 7.c: 104-02.d2.c1_wide-range-closed-up-continues, 104-02.d2.c2_wide-range-in-strong-climb; 7.g: no ideas: The only pattern that reached t 2 (the 1-day range before a 3-day rise, F2) changes sign on the two shifted grids and appears at no other horizon (F3). It comes from about 170 cells on three coins (F4), against roughly fifteen angles tried (F5), so no pattern in this backtest can be told apart from chance and none supports an idea in rising agitated markets on the long side. | 1.03 | 12.0 |
| 087-02.b1_scaled-three-day-rise-continues | 087-02_agitated-push-off-low-continues | plan | no effect (-0.44) | not profitable enough (failed: Calmar) | - | 7.c: 087-02.b1.c1_large-scaled-push-five-days; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.02 | 11.3 |

## Consumption
22 ideas, 22.79 USD, 264.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 4.23 | 11.6 |
| step4_backtest | 0.00 | 180.4 |
| step5_verdict | 3.93 | 13.5 |
| step6_check | 0.00 | 0.8 |
| chart_files | 0.00 | 0.4 |
| step7_7.e | 1.01 | 2.9 |
| step7_7.d | 2.08 | 6.3 |
| step7_7.c | 2.68 | 7.3 |
| step7_7.a | 0.00 | 0.3 |
| step7_7.g | 5.54 | 13.0 |
| step7_7.b | 3.32 | 9.3 |
| similarity_check | 0.00 | 0.5 |
| common_record | 0.00 | 15.2 |
| portfolio_update | 0.00 | 2.8 |
