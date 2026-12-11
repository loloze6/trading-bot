# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 122-01_floor-break-after-long-quiet | - | missing-components | - | - | - | - | 0.09 | 0.4 |
| 122-02_floor-break-small-swings | - | plan | no effect (-0.73) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-02.c1_floor-break-slides-slowly, 122-02.c2_20-day-floor-20-day-slide | 0.73 | 13.4 |
| 122-03_floor-break-after-many-tests | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 101-01.b1_slip-from-high-more-coins | 101-01_slip-from-high-weeks-decline | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 101-01.b1.b1_slip-from-high-ten-days; 7.g: 101-01.b1.g1_deep-slip-ten-day-fall | 1.29 | 15.1 |
| 101-01.b2_deep-slip-ten-day-decline | 101-01_slip-from-high-weeks-decline | plan | no effect (-0.64) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 101-01.b2.c1_deep-slip-five-day-decline, 101-01.b2.c2_deep-slip-three-week-decline, 101-01.b2.c3_absolute-depth-slip-decline; 7.g: 101-01.b2.g1_forty-day-high-slip-decline | 1.12 | 14.9 |
| 101-02_slip-from-high-staged-slide | - | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 101-02.b1_peak-slip-all-coins; 7.g: 101-02.g1_deep-slip-ten-day-slide | 1.12 | 15.9 |
| 101-02.b1_peak-slip-all-coins | 101-02_slip-from-high-staged-slide | plan | no effect (+0.48) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 101-02.b1.c1_calm-uptrend-slip-next-ten-days, 101-02.b1.c2_calm-uptrend-slip-twenty-days; 7.g: 101-02.b1.g1_calm-uptrend-raw-slip-continuation | 1.14 | 14.8 |
| 101-01.b1.b1_slip-from-high-ten-days | 101-01.b1_slip-from-high-more-coins | plan | no effect (-0.86) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 101-01.b1.b1.c1_weak-month-keeps-falling, 101-01.b1.b1.c2_slip-from-high-twenty-days; 7.g: 101-01.b1.b1.g1_calm-uptrend-low-range-position, 101-01.b1.b1.g2_absolute-usual-move-slip, 101-01.b1.b1.g3_calm-uptrend-weak-month-fades | 1.13 | 14.7 |

## Consumption
8 ideas, 6.73 USD, 89.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.78 | 3.6 |
| step4_backtest | 0.00 | 69.6 |
| step5_verdict | 1.24 | 4.2 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 2.15 | 5.7 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 0.94 | 2.0 |
| step7_7.c | 1.61 | 4.1 |
