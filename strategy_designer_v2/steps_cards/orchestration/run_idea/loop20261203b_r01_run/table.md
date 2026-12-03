# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_lower-shadow-length-rebound | - | missing-components | - | - | - | - | 0.07 | 0.3 |
| 102-02_intraday-fall-recovery-share | - | missing-components | - | - | - | - | 0.07 | 0.4 |
| 102-03_range-low-sweep-reclaim | - | missing-components | - | - | - | - | 0.08 | 0.5 |
| 076-02_choppy-agitated-low-close-rebound | - | plan | inconclusive (+1.55) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 076-02.b1_wide-day-low-close-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.24 | 11.2 |

## Consumption
4 ideas, 1.47 USD, 12.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.31 | 1.6 |
| step4_backtest | 0.00 | 7.9 |
| step5_verdict | 0.20 | 0.7 |
| step6_check | 0.00 | 0.0 |
| chart_files | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.g | 0.55 | 1.0 |
| step7_7.b | 0.41 | 1.1 |
