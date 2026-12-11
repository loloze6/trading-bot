# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 122-01_falling-market-weakness-continues | - | plan | no effect (+0.19) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-01.c1_calm-falling-weakness-continues | 1.91 | 12.1 |
| 122-02_falling-market-drawdown-extends | - | plan | no effect (-0.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-02.c1_calm-falling-drawdown-extends, 122-02.c2_calm-bear-weakness-continues, 122-02.c3_agitated-bear-weakness-rebounds | 0.63 | 12.5 |
| 122-03_falling-market-persistent-selling | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | 7.a: 122-03.a1_persistent-selling-forecast-rebuilt; 7.g: no ideas: The idea was never traded because its component never went below 0 (F1), and when recomputed from the closes neither the down-day share nor the 20-day return predicts further falls in the falling regime (F2–F5). The one slope past t 2 (F6) does not stand out against the 36 angles read, and the deep-fall rebound (F5, F7) is already held on the map in falling agitated. The test itself needs repairing (a down-day share that can produce a short) before the theme can be judged. | 1.56 | 13.6 |

## Consumption
3 ideas, 4.11 USD, 38.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.39 | 1.1 |
| step4_backtest | 0.00 | 30.7 |
| step5_verdict | 0.77 | 2.3 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.57 | 1.1 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.49 | 0.9 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 0.88 | 1.6 |
