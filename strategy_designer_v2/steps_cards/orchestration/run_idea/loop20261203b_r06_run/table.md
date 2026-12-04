# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 107-01_long-lower-shadow-rebound | - | plan | inconclusive (+1.99) | not profitable enough (failed: Calmar) | - | 7.b: 107-01.b1_lower-shadow-rebound-more-coins | 0.63 | 9.3 |
| 102-02_pullback-share-toward-mean | - | missing-components | - | - | - | - | 0.06 | 0.2 |
| 107-02_shadow-share-of-range-rise | - | plan | inconclusive (+1.97) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 107-02.b1_shadow-share-more-coins | 0.48 | 8.6 |
| 107-03_shadow-trend-resumption-ten-days | - | plan | no effect (-1.61) | not profitable enough (failed: Calmar) | - | 7.c: 107-03.c1_shadow-within-fresh-run-up; 7.g: no ideas: The brief's lower-shadow effect is not in the data at any horizon (F1, F2), and the only pattern near significance, short-term continuation near the 20-day high (F4), does not stand out after the many angles read (F5); it also repeats ideas the regime map already holds in rising agitated long (034-01 nearness to high, 034-01.e1 breakout distance, 038-02 range scaled continuation, 103-02.d1.e2 twenty-day strength), so it is not a discovery. | 1.07 | 10.4 |
| 107-01.b1_lower-shadow-rebound-more-coins | 107-01_long-lower-shadow-rebound | plan | inconclusive (+1.99) | not profitable enough (failed: Calmar) | - | 7.b: 107-01.b1.b1_red-day-lower-shadow-rebound | 0.64 | 9.2 |

## Consumption
5 ideas, 2.88 USD, 37.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.37 | 1.4 |
| step4_backtest | 0.00 | 28.7 |
| step5_verdict | 0.79 | 2.7 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.40 | 1.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.c | 0.40 | 1.1 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.94 | 2.3 |
