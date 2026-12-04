# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 107-01_up-day-share-continuation | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 107-02_spread-out-rise-continuation | - | plan | inconclusive (+1.80) | profitable enough | - | 7.b: 107-02.b1_steady-rise-more-coins; 7.e: 107-02.e1_calm-rise-five-day-continuation, 107-02.e2_recent-up-close-share-continuation | 1.18 | 11.1 |
| 107-03_unusual-up-day-share-rise | - | missing-components | - | - | - | - | 0.07 | 0.2 |
| 107-02.e1_calm-rise-five-day-continuation | 107-02_spread-out-rise-continuation | plan | no effect (+0.74) | profitable enough | - | 7.c: 107-02.e1.c1_swing-scaled-five-day-continuation, 107-02.e1.c2_swing-scaled-twenty-day-continuation; 7.e: 107-02.e1.e1_calm-rise-five-day-twenty | 1.41 | 11.9 |
| 107-02.e2_recent-up-close-share-continuation | 107-02_spread-out-rise-continuation | missing-components | - | - | - | - | 0.09 | 0.5 |
| 107-02.e1.e1_calm-rise-five-day-twenty | 107-02.e1_calm-rise-five-day-continuation | plan | no effect (-0.01) | profitable enough | - | 7.c: 107-02.e1.e1.c1_calm-rise-five-day-ten, 107-02.e1.e1.c2_calm-steady-up-day-share; 7.e: 107-02.e1.e1.e1_calm-swing-scaled-week-continues | 1.10 | 11.5 |
| 107-02.e1.e1.e1_calm-swing-scaled-week-continues | 107-02.e1.e1_calm-rise-five-day-twenty | plan | no effect (+0.55) | profitable enough | - | 7.c: 107-02.e1.e1.e1.c1_calm-two-week-scaled-rise-continues, 107-02.e1.e1.e1.c2_calm-two-week-up-day-share-continues; 7.e: 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range | 1.08 | 11.4 |
| 107-02.e1.e1.e1.e1_calm-swing-scaled-week-full-range | 107-02.e1.e1.e1_calm-swing-scaled-week-continues | plan | inconclusive (+1.03) | profitable enough | - | 7.b: 107-02.e1.e1.e1.e1.b1_swing-scaled-week-all-coins; 7.e: 0 ideas, 1 discoveries (2 explorations) | 1.08 | 11.8 |

## Consumption
8 ideas, 6.11 USD, 59.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.66 | 2.9 |
| step4_backtest | 0.00 | 41.0 |
| step5_verdict | 0.88 | 2.6 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.c | 1.56 | 4.3 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 0.73 | 1.8 |
| step7_7.e | 2.29 | 6.0 |
