# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_feeble-rebound-after-sharp-drop | - | plan | no effect (+0.45) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | reduces the cause (+0.42 in the window, +1.24 outside, confirmed outside) | - | 7.c: 133-01.c1_feeble-rebound-catches-up | 2.19 | 13.9 |
| 133-02_close-pinned-near-fall-low | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | does not reduce the cause (+0.00 in the window, -2.85 outside, not confirmed outside) | - | 7.a: 133-02.a1_feeble-rebound-all-coins; 7.g: no ideas: The brief's situation is too rare in rising agitated bars to grade (19 cases), and its few cases point the other way without grading. Nothing else stood out once the many angles were weighed: the only strong pattern repeats rising-market nearness-to-high continuation the map already holds, and the rest (5-day momentum, weekday, volatility level, choppy agitated range position, sharp falls by regime) cannot be told from chance. | 1.24 | 13.8 |
| 133-01.c1_feeble-rebound-catches-up | 133-01_feeble-rebound-after-sharp-drop | plan | no effect (-1.50) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | reduces the cause (+1.15 in the window, +2.08 outside, confirmed outside) | - | 7.c: 133-01.c1.c1_deep-fall-dip-buy; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.18 | 14.5 |
| 134-01_calm-failed-rebound-slide | - | plan | no effect (+0.51) | not profitable enough (failed: Calmar) | reduces the cause (+1.19 in the window, +0.95 outside, confirmed outside) | - | 7.c: 134-01.c1_calm-sharp-fall-weak-reaction; 7.g: 134-01.g1_calm-sharp-fall-recovery-shortfall | 1.24 | 14.8 |
| 134-01.g1_calm-sharp-fall-recovery-shortfall | 134-01_calm-failed-rebound-slide | plan | inconclusive (+1.92) | not profitable enough (failed: Calmar) | reduces the cause (+1.19 in the window, +0.95 outside, confirmed outside) | - | 7.b: 134-01.g1.b1_calm-failed-rebound-more-coins; 7.g: 134-01.g1.g1_calm-downtrend-failed-rebound-slide | 0.97 | 13.8 |
| 134-01.g1.b1_calm-failed-rebound-more-coins | 134-01.g1_calm-sharp-fall-recovery-shortfall | plan | inconclusive (+1.97) | not profitable enough (failed: Calmar) | reduces the cause (+1.19 in the window, +0.95 outside, confirmed outside) | - | 7.b: 134-01.g1.b1.b1_calm-failed-rebound-all-coins, 134-01.g1.b1.b2_falling-calm-failed-rebound-slide; 7.g: 134-01.g1.b1.g1_falling-calm-weak-rebound-slide | 1.19 | 14.9 |
| 134-01.g1.b1.b2_falling-calm-failed-rebound-slide | 134-01.g1.b1_calm-failed-rebound-more-coins | plan | inconclusive (+2.00) | not profitable enough (failed: Calmar) | reduces the cause (+1.55 in the window, +1.88 outside, confirmed outside) | - | 7.b: 134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins; 7.g: 134-01.g1.b1.b2.g1_calm-failed-rebound-any-trend | 0.98 | 14.1 |
| 134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins | 134-01.g1.b1.b2_falling-calm-failed-rebound-slide | plan | inconclusive (+1.94) | not profitable enough (failed: Calmar) | reduces the cause (+4.69 in the window, +1.88 outside, confirmed outside) | - | 7.b: 134-01.g1.b1.b2.b1.b1_failed-rebound-all-coins; 7.g: 134-01.g1.b1.b2.b1.g1_calm-sharp-fall-continues, 134-01.g1.b1.b2.b1.g2_calm-sharp-fall-ten-days | 1.19 | 15.0 |
| 134-01.g1.g1_calm-downtrend-failed-rebound-slide | 134-01.g1_calm-sharp-fall-recovery-shortfall | plan | no effect (+0.39) | not profitable enough (failed: Calmar) | reduces the cause (+0.67 in the window, +6.31 outside, confirmed outside) | - | 7.c: 134-01.g1.g1.c1_raw-slide-after-sharp-fall; 7.g: 134-01.g1.g1.g1_calm-sharp-fall-slide-continues | 1.24 | 15.2 |
| 134-01.g1.b1.g1_falling-calm-weak-rebound-slide | 134-01.g1.b1_calm-failed-rebound-more-coins | plan | confirmed (+2.66) | not profitable enough (failed: Calmar) | reduces the cause (+0.67 in the window, +6.31 outside, confirmed outside) | - | 7.d: 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.26 | 15.3 |
| 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days | 134-01.g1.b1.g1_falling-calm-weak-rebound-slide | plan | confirmed (+2.11) | not profitable enough (failed: Calmar) | reduces the cause (+1.55 in the window, +1.88 outside, confirmed outside) | - | 7.d: 134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide, 134-01.g1.b1.g1.d1.d2_fresh-slide-falls-further | 0.78 | 14.4 |
| 134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide | 134-01.g1.b1.g1.d1_calm-slide-falls-twenty-days | plan | inconclusive (+2.00) | not profitable enough (failed: Calmar) | reduces the cause (+8.65 in the window, -1.62 outside, not confirmed outside) | - | 7.b: 134-01.g1.b1.g1.d1.d1.b1_sharper-fall-more-coins | 0.73 | 13.7 |

## Consumption
12 ideas, 14.21 USD, 173.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.76 | 8.2 |
| step4_backtest | 0.00 | 131.5 |
| step5_verdict | 2.54 | 8.7 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.2 |
| judge | 0.00 | 2.3 |
| step7_7.g | 4.15 | 10.2 |
| step7_7.d | 0.91 | 2.6 |
| step7_7.a | 0.35 | 0.7 |
| step7_7.b | 1.65 | 4.2 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 1.85 | 4.3 |
| similarity_check | 0.00 | 0.2 |
