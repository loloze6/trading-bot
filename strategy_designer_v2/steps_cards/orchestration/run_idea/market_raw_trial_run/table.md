# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 135-01_laggards-catch-up-in-broad-rises | - | untestable | - | - | - | - | - | 1.39 | 0.7 |
| 135-02_laggards-rise-in-broad-rises | - | plan | no effect (+0.95) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 135-02.c1_laggards-keep-lagging-broad-rises, 135-02.c2_broad-rise-relative-momentum-continues; 7.g: 135-02.g1_market-wide-sharp-fall-rebound | 2.83 | 31.3 |

## Consumption
2 ideas, 4.22 USD, 32.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.74 | 1.3 |
| step4_backtest | 0.00 | 27.1 |
| step5_verdict | 0.24 | 0.9 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.g | 0.62 | 1.2 |
| step7_7.c | 0.61 | 1.3 |
