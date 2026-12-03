# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_closeness-to-mean-in-swings | - | missing-components | - | - | - | - | 0.09 | 0.4 |
| 102-02_pullback-share-toward-mean | - | missing-components | - | - | - | - | 0.06 | 0.3 |
| 087-02_agitated-push-off-low-continues | - | plan | inconclusive (+1.50) | not profitable enough (failed: Calmar) | - | 7.b: 087-02.b1_scaled-three-day-rise-continues, 087-02.b2_scaled-rise-continues-five-days, 087-02.b3_push-off-low-more-coins; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.38 | 11.9 |
| 103-01_wide-range-day-rise | - | plan | inconclusive (+1.29) | not profitable enough (failed: Calmar) | - | 7.b: 103-01.b1_wide-range-day-more-coins, 103-01.b2_wide-range-day-3-day-rise; 7.g: 103-01.g1_quiet-coin-in-agitated-uptrend | 1.03 | 13.0 |
| 104-01_wide-three-day-range-rise | - | plan | inconclusive (+1.23) | not profitable enough (failed: Calmar) | - | 7.b: 104-01.b1_wide-three-day-range-more-coins; 7.g: no ideas: Over 13 measures, 5 horizons, coins, windows and weekdays, the multi-day range shows no graded effect. The only pattern near t 2.4 (nearness to the 20-day high) is not clear of chance given the number of tests, flips on ETH, and is already held on the regime map for rising markets. | 0.95 | 11.9 |
| 103-02_range-over-return-swing-rise | - | plan | confirmed (+2.76) | not profitable enough (failed: Calmar) | - | 7.d: 103-02.d1_wide-day-in-intact-uptrend, 103-02.d2_wide-day-near-recent-high, 103-02.d3_wide-day-ten-day-hold; 7.g: no ideas: Over about ten angles on only 115 independent regime cases, nothing stood out from chance. The only pattern with t above 2 (closeness to the 20-day high, F4) is fragile across grid offsets and is already held in rising agitated long markets by 034-01 and its follow-ups. The direction-of-wide-day split (F3) is too weak (t 1.52) to propose. | 1.18 | 12.3 |
| 103-02.d1_wide-day-in-intact-uptrend | 103-02_range-over-return-swing-rise | plan | inconclusive (+1.38) | profitable enough | - | 7.b: 103-02.d1.b1_wide-day-uptrend-more-coins; 7.e: 103-02.d1.e1_wide-day-three-day-rise, 103-02.d1.e2_agitated-uptrend-twenty-day-strength | 1.05 | 11.6 |
| 103-02.d2_wide-day-near-recent-high | 103-02_range-over-return-swing-rise | plan | inconclusive (+1.76) | not profitable enough (failed: Calmar) | - | 7.b: 103-02.d2.b1_wide-day-near-high-more-coins, 103-02.d2.b2_wide-day-rises-three-days | 0.65 | 10.6 |
| 103-02.d3_wide-day-ten-day-hold | 103-02_range-over-return-swing-rise | plan | no effect (-0.29) | not profitable enough (failed: Calmar) | - | 7.c: 103-02.d3.c1_wide-day-three-day-rise, 103-02.d3.c2_ranked-wide-day-rebound | 0.70 | 10.2 |
| 103-02.d1.e1_wide-day-three-day-rise | 103-02.d1_wide-day-in-intact-uptrend | plan | confirmed (+2.80) | not profitable enough (failed: Calmar) | - | 7.d: 103-02.d1.e1.d1_wide-day-with-strong-momentum, 103-02.d1.e1.d2_wide-day-scaled-by-trend | 0.69 | 10.6 |

## Consumption
10 ideas, 7.78 USD, 92.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.83 | 4.2 |
| step4_backtest | 0.00 | 67.8 |
| step5_verdict | 1.52 | 5.4 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.1 |
| step7_7.e | 0.42 | 1.4 |
| step7_7.d | 1.01 | 3.0 |
| step7_7.c | 0.41 | 1.2 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.g | 1.57 | 3.7 |
| step7_7.b | 2.01 | 5.4 |
| similarity_check | 0.00 | 0.2 |
