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
| 103-02.d1.e1.d1_wide-day-with-strong-momentum | 103-02.d1.e1_wide-day-three-day-rise | missing-components | - | - | - | - | 0.07 | 0.3 |
| 103-02.d1.e1.d2_wide-day-scaled-by-trend | 103-02.d1.e1_wide-day-three-day-rise | missing-components | - | - | - | - | 0.08 | 0.5 |
| 103-02.d1.e2_agitated-uptrend-twenty-day-strength | 103-02.d1_wide-day-in-intact-uptrend | plan | confirmed (+2.32) | profitable enough | - | - | 0.25 | 28.4 |
| 104-02_three-day-range-over-swing-rise | - | missing-components | - | - | - | - | 0.08 | 0.4 |
| 103-03_wide-down-day-rebound | - | plan | no effect (-0.28) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-03.c1_wide-up-day-continues, 103-03.c2_wide-day-high-close; 7.g: no ideas: The tested width grade, the forecast, the prior returns, close location, volatility, weekday, year, coin and window show no pattern beyond chance; the one candidate, nearness to the 20-day high, fails across grid offsets, coins and windows and repeats ideas the regime map already holds in rising agitated long. | 1.16 | 11.3 |
| 104-03_wide-three-day-fall-rebound | - | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 104-03.b1_wide-three-day-rise-continues; 7.g: 104-03.g1_wide-three-day-rise-continuation | 1.05 | 11.6 |

## Consumption
16 ideas, 12.59 USD, 156.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.40 | 7.2 |
| step4_backtest | 0.00 | 101.7 |
| step5_verdict | 2.26 | 7.9 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.e | 0.42 | 1.4 |
| step7_7.d | 1.01 | 3.0 |
| step7_7.c | 1.17 | 3.3 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.g | 2.96 | 6.5 |
| step7_7.b | 2.38 | 6.5 |
| similarity_check | 0.00 | 0.3 |
| common_record | 0.00 | 15.2 |
| portfolio_update | 0.00 | 2.8 |
