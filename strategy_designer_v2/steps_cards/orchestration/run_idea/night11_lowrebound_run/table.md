# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 091-01_down-month-closing-low-rebound | - | plan | no effect (+0.97) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-01.c1_down-month-bounce-fails, 091-01.c2_deep-fall-new-low-rebound, 091-01.c3_shallow-fall-new-low-breakdown | 1.65 | 6.6 |
| 091-02_monthly-loss-depth-low-rebound | - | plan | inconclusive (+1.59) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 091-02.b1_monthly-loss-depth-rebound-more-coins; 7.g: 091-02.g1_heavy-volume-monthly-low-rebound | 1.30 | 8.1 |
| 092-01_flat-month-low-breakdown-fall | - | plan | inconclusive (+1.04) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 092-01.b1_flat-month-low-usual-move-graded, 092-01.b2_flat-month-low-ten-day-fall; 7.g: 092-01.g1_flat-month-low-ten-day-fall, 092-01.g2_light-volume-flat-month-breakdown | 1.22 | 8.4 |
| 092-02_choppy-range-low-breakdown-fall | - | plan | no effect (+0.53) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 092-02.c1_choppy-range-low-ten-day-fall, 092-02.c2_choppy-deep-slide-low-continues; 7.g: 092-02.g2_choppy-monthly-slide-keeps-falling | 4.73 | 21.8 |
| 093-01_choppy-near-high-continuation-rise | - | plan | inconclusive (+1.52) | not profitable enough (failed: Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 093-01.b1_choppy-near-high-carry-more-coins; 7.g: 093-01.g1_choppy-deep-below-high-falls | 0.92 | 7.4 |
| 093-02_choppy-far-below-high-fall | - | plan | inconclusive (+1.52) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 093-02.b1_choppy-far-below-high-fall-wider; 7.g: 093-02.g1_choppy-month-high-distance-both, 093-02.g2_choppy-deep-gap-ten-day-fall | 1.37 | 8.8 |
| 092-03_light-volume-range-low-fall | - | plan | inconclusive (+1.18) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 092-03.b1_light-volume-range-low-more-coins; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.16 | 8.3 |
| 094-01_light-volume-day-week-fall | - | plan | inconclusive (+2.19) | not profitable enough (failed: Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 094-01.b1_very-thin-day-week-fall, 094-01.b2_thin-day-two-week-fall, 094-01.b3_light-volume-more-coins; 7.g: 094-01.g1_light-volume-rise-fades | 1.17 | 8.0 |

## Consumption
8 ideas, 13.51 USD, 77.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.64 | 4.4 |
| step4_backtest | 0.00 | 33.2 |
| step5_verdict | 1.51 | 5.5 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 3.43 | 10.1 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 2.48 | 7.3 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 4.45 | 16.4 |
