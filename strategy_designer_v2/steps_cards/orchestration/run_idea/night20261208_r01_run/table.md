# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-01_young-fall-keeps-falling | - | plan | no effect (-0.61) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-01.c1_young-decline-bounces-given-back, 114-01.c2_young-declines-rebound | 0.86 | 10.5 |
| 114-02_young-fall-bounce-given-back | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 114-03_sharp-break-young-rebound | - | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.g: 114-03.g1_aged-downtrend-keeps-sliding, 114-03.g2_young-decline-bounce-continues | 0.89 | 11.7 |
| 115-01_choppy-deep-below-high-slides | - | plan | no effect (+0.48) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 115-01.c1_choppy-raw-depth-slides; 7.g: 115-01.g1_swing-scaled-choppy-depth-slide, 115-01.g2_calm-chop-depth-slide | 1.47 | 14.9 |
| 114-03.g1_aged-downtrend-keeps-sliding | 114-03_sharp-break-young-rebound | plan | inconclusive (-0.95) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-03.g1.b1_aged-downtrend-more-coins, 114-03.g1.b2_aged-calm-downtrend-slides; 7.g: 114-03.g1.g1_choppy-slide-twenty-day-continuation, 114-03.g1.g2_lost-uptrend-slide-continues | 1.25 | 11.3 |
| 114-03.g1.b1_aged-downtrend-more-coins | 114-03.g1_aged-downtrend-keeps-sliding | plan | inconclusive (+1.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. The tested idea is short of the bar with no more data available (F1, F6), and its effect neither grows with the fall's age nor holds in any coin, year, regime or horizon (F2–F5); the only clear effect is in the choppy regime, off this brief's falling-market situation (F8).; 7.g: 0 ideas, 2 discoveries (2 explorations) | 0.93 | 12.0 |

## Consumption
6 ideas, 5.51 USD, 60.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.66 | 3.5 |
| step4_backtest | 0.00 | 44.1 |
| step5_verdict | 0.97 | 3.1 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.93 | 4.7 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 0.74 | 2.1 |
| step7_7.c | 1.22 | 2.8 |
