# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_feeble-rebound-after-sharp-drop | - | plan | no effect (+0.45) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | reduces the cause (+0.42 in the window, +1.24 outside, confirmed outside) | - | 7.c: 133-01.c1_feeble-rebound-catches-up | 2.19 | 13.9 |
| 133-02_close-pinned-near-fall-low | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | does not reduce the cause (+0.00 in the window, -2.85 outside, not confirmed outside) | - | 7.a: 133-02.a1_feeble-rebound-all-coins; 7.g: no ideas: The brief's situation is too rare in rising agitated bars to grade (19 cases), and its few cases point the other way without grading. Nothing else stood out once the many angles were weighed: the only strong pattern repeats rising-market nearness-to-high continuation the map already holds, and the rest (5-day momentum, weekday, volatility level, choppy agitated range position, sharp falls by regime) cannot be told from chance. | 1.24 | 13.8 |
| 133-01.c1_feeble-rebound-catches-up | 133-01_feeble-rebound-after-sharp-drop | plan | no effect (-1.50) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | reduces the cause (+1.15 in the window, +2.08 outside, confirmed outside) | - | 7.c: 133-01.c1.c1_deep-fall-dip-buy; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.18 | 14.5 |
| 134-01_calm-failed-rebound-slide | - | plan | no effect (+0.51) | not profitable enough (failed: Calmar) | reduces the cause (+1.19 in the window, +0.95 outside, confirmed outside) | - | 7.c: 134-01.c1_calm-sharp-fall-weak-reaction; 7.g: 134-01.g1_calm-sharp-fall-recovery-shortfall | 1.24 | 14.8 |
| 134-01.g1_calm-sharp-fall-recovery-shortfall | 134-01_calm-failed-rebound-slide | plan | inconclusive (+1.92) | not profitable enough (failed: Calmar) | reduces the cause (+1.19 in the window, +0.95 outside, confirmed outside) | - | 7.b: 134-01.g1.b1_calm-failed-rebound-more-coins; 7.g: 134-01.g1.g1_calm-downtrend-failed-rebound-slide | 0.97 | 13.8 |

## Consumption
5 ideas, 6.83 USD, 70.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.92 | 3.9 |
| step4_backtest | 0.00 | 53.5 |
| step5_verdict | 1.06 | 3.6 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| judge | 0.00 | 1.0 |
| step7_7.g | 1.87 | 4.3 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.35 | 0.6 |
| step7_7.b | 0.25 | 0.7 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 1.38 | 3.0 |
