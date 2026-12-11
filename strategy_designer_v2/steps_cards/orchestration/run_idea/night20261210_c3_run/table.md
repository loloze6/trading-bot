# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 122-01_floor-break-after-long-quiet | - | missing-components | - | - | - | - | 0.09 | 0.4 |
| 122-02_floor-break-small-swings | - | plan | no effect (-0.73) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-02.c1_floor-break-slides-slowly, 122-02.c2_20-day-floor-20-day-slide | 0.73 | 13.4 |
| 122-03_floor-break-after-many-tests | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 101-01.b1_slip-from-high-more-coins | 101-01_slip-from-high-weeks-decline | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 101-01.b1.b1_slip-from-high-ten-days; 7.g: 101-01.b1.g1_deep-slip-ten-day-fall | 1.29 | 15.1 |
| 101-01.b2_deep-slip-ten-day-decline | 101-01_slip-from-high-weeks-decline | plan | no effect (-0.64) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 101-01.b2.c1_deep-slip-five-day-decline, 101-01.b2.c2_deep-slip-three-week-decline, 101-01.b2.c3_absolute-depth-slip-decline; 7.g: 101-01.b2.g1_forty-day-high-slip-decline | 1.12 | 14.9 |

## Consumption
5 ideas, 3.33 USD, 44.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.50 | 2.3 |
| step4_backtest | 0.00 | 34.2 |
| step5_verdict | 0.63 | 2.2 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.85 | 2.2 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.56 | 1.1 |
| step7_7.c | 0.79 | 2.0 |
