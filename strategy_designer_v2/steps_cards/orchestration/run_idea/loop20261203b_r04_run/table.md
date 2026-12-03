# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_days-since-new-low-rise | - | missing-components | - | - | - | - | 1.04 | 0.3 |
| 051-02_falling-agitated-range-scaled-next-day-rebound | - | plan | no effect (+0.70) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 051-02.c1_wide-violent-fall-rebounds, 051-02.c2_scaled-fall-two-day-rebound | 0.69 | 10.0 |
| 102-02_days-since-lowest-close-rise | - | missing-components | - | - | - | - | 0.12 | 0.5 |

## Consumption
3 ideas, 1.85 USD, 10.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.24 | 1.1 |
| step4_backtest | 0.00 | 7.8 |
| step5_verdict | 0.18 | 0.6 |
| step6_check | 0.00 | 0.0 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.44 | 1.2 |
