# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 107-01_light-volume-fall-rebound | - | plan | no effect (+0.90) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 107-01.c1_deep-quiet-dip-quick-rebound | 0.69 | 9.5 |
| 107-02_deep-thin-fall-rebound | - | plan | no effect (+0.70) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 107-02.c1_dip-within-recent-advance; 7.g: no ideas: In choppy calm, neither the light-volume fall nor any other bar feature I examined (returns over 1 to 20 days, volume ratios, close location, range width, distance from the 20-day high and low, volatility level, weekday, window) gives a long-side effect that stands out from chance on 86 independent 5-day cases. The brief's effect is not in this data. | 1.03 | 9.8 |

## Consumption
2 ideas, 1.72 USD, 19.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.19 | 0.9 |
| step4_backtest | 0.00 | 14.4 |
| step5_verdict | 0.36 | 1.1 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.38 | 0.8 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.78 | 1.8 |
