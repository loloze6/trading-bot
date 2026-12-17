# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_high-funding-gap-then-falls | - | missing-components | - | - | - | - | - | 1.34 | 0.4 |
| 133-02_low-funding-gap-then-rises | - | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-03_sustained-high-funding-lags-market | - | untestable | - | - | - | - | - | 0.10 | 0.5 |
| 133-04_sustained-low-funding-beats-market | - | untestable | - | - | - | - | - | 0.08 | 0.3 |
| 133-05_dip-under-high-funding-cascades | - | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | - | 0.60 | 16.0 |
| 133-06_rise-under-low-funding-squeezes | - | missing-components | - | - | - | - | - | 0.10 | 0.5 |
| 133-07_high-funding-demand-persists | - | missing-components | - | - | - | - | - | 0.09 | 0.4 |

## Consumption
7 ideas, 2.40 USD, 18.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.97 | 3.5 |
| step4_backtest | 0.00 | 13.5 |
| step5_verdict | 0.43 | 1.4 |
| step6_check | 0.00 | 0.0 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
