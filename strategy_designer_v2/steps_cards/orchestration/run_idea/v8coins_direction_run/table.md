# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_feeble-rebound-after-sharp-drop | - | plan | no effect (+0.45) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | reduces the cause (+0.42 in the window, +1.24 outside, confirmed outside) | - | 7.c: 133-01.c1_feeble-rebound-catches-up | 2.19 | 13.9 |
| 133-02_close-pinned-near-fall-low | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | does not reduce the cause (+0.00 in the window, -2.85 outside, not confirmed outside) | - | 7.a: 133-02.a1_feeble-rebound-all-coins; 7.g: no ideas: The brief's situation is too rare in rising agitated bars to grade (19 cases), and its few cases point the other way without grading. Nothing else stood out once the many angles were weighed: the only strong pattern repeats rising-market nearness-to-high continuation the map already holds, and the rest (5-day momentum, weekday, volatility level, choppy agitated range position, sharp falls by regime) cannot be told from chance. | 1.24 | 13.8 |
| 133-01.c1_feeble-rebound-catches-up | 133-01_feeble-rebound-after-sharp-drop | plan | no effect (-1.50) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | reduces the cause (+1.15 in the window, +2.08 outside, confirmed outside) | - | 7.c: 133-01.c1.c1_deep-fall-dip-buy; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.18 | 14.5 |

## Consumption
3 ideas, 4.62 USD, 42.2 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.67 | 2.7 |
| step4_backtest | 0.00 | 32.2 |
| step5_verdict | 0.64 | 2.2 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| judge | 0.00 | 0.6 |
| step7_7.g | 0.99 | 2.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.35 | 0.6 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.95 | 1.9 |
