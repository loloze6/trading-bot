# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_days-since-new-low-rise | - | plan | no effect (-1.93) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 102-01.c1_fresh-low-bounces-short, 102-01.c2_fresh-low-weekly-rebound | 0.71 | 13.2 |
| 110-01_lower-shadow-rebound-graded | - | plan | no effect (-0.45) | profitable enough | - | 7.c: 110-01.c1_sharp-fall-next-day-rebound, 110-01.c2_close-at-low-short-rebound; 7.e: 110-01.e1_aged-falling-agitated-rebound | 1.27 | 13.9 |
| 102-02_days-since-lowest-close-rise | - | plan | no effect (-0.00) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 102-02.c1_fresh-closing-low-rebound, 102-02.c2_fresh-low-five-day-rebound | 0.80 | 12.9 |
| 107-02_climax-volume-quick-normalisation | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 110-02_close-recovery-off-low | - | plan | no effect (-1.20) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 110-02.c1_weak-close-next-day-rebound, 110-02.c2_down-day-one-day-reversal | 0.67 | 12.7 |

## Consumption
5 ideas, 3.56 USD, 53.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.59 | 2.9 |
| step4_backtest | 0.00 | 42.5 |
| step5_verdict | 0.75 | 2.4 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.61 | 1.5 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 1.61 | 3.8 |
