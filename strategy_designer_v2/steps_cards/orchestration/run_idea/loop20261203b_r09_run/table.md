# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_days-since-new-low-rise | - | missing-components | - | - | - | - | 0.06 | 0.2 |
| 107-01_climax-volume-fade-rebound | - | missing-components | - | - | - | - | 0.16 | 0.7 |
| 102-02_days-since-lowest-close-rise | - | missing-components | - | - | - | - | 0.06 | 0.2 |
| 107-02_climax-volume-quick-normalisation | - | missing-components | - | - | - | - | 0.08 | 0.3 |
| 103-01.e1_aged-agitated-decline-ten-day-rebound | 103-01_aged-falling-agitated-stretch-rise | plan | no effect (+0.29) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-01.e1.c1_aged-agitated-decline-five-day-rebound, 103-01.e1.c2_month-old-agitated-decline-rebounds | 0.80 | 11.0 |

## Consumption
5 ideas, 1.15 USD, 12.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.46 | 1.9 |
| step4_backtest | 0.00 | 8.8 |
| step5_verdict | 0.17 | 0.5 |
| step6_check | 0.00 | 0.0 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.c | 0.53 | 1.1 |
