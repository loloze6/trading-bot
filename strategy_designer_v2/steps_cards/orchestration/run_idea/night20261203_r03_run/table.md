# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 096-01_wide-low-close-day-continues-down | - | plan | no effect (+0.33) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising calm markets, wide low-closing down days are followed by a rebound over 1–3 days (F2, F4), and the regime's own rise works against every short (F5). The only sign of a graded 5-day decline flips with the sampling grid and rests on 11 cases (F3, F4), so the theme's short-side effect is not in the data. | 0.71 | 9.7 |
| 096-02_large-fall-against-swing-continues | - | plan | no effect (-0.42) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-02.c1_shock-decline-over-weeks, 096-02.c2_calm-uptrend-ten-day-slide-continues; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.49 | 11.3 |

## Consumption
2 ideas, 2.20 USD, 21.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.22 | 1.2 |
| step4_backtest | 0.00 | 14.2 |
| step5_verdict | 0.41 | 1.5 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.55 | 1.2 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.c | 1.02 | 2.7 |
