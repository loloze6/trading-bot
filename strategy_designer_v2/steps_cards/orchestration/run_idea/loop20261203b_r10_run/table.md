# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 107-01_light-volume-fall-rebound | - | plan | no effect (+0.90) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 107-01.c1_deep-quiet-dip-quick-rebound | 0.69 | 9.5 |
| 107-02_deep-thin-fall-rebound | - | plan | no effect (+0.70) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 107-02.c1_dip-within-recent-advance; 7.g: no ideas: In choppy calm, neither the light-volume fall nor any other bar feature I examined (returns over 1 to 20 days, volume ratios, close location, range width, distance from the 20-day high and low, volatility level, weekday, window) gives a long-side effect that stands out from chance on 86 independent 5-day cases. The brief's effect is not in this data. | 1.03 | 9.8 |
| 103-01.g2.d1.e1_calm-chop-widening-two-day-lift | 103-01.g2.d1_wide-cluster-lift-after-gains | plan | inconclusive (+1.53) | profitable enough | - | 7.b: 103-01.g2.d1.e1.b1_calm-chop-widening-all-coins; 7.e: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift | 0.91 | 10.3 |
| 103-01.g2.d1.e2_widened-down-day-lift | 103-01.g2.d1_wide-cluster-lift-after-gains | plan | no effect (+0.79) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-01.g2.d1.e2.c1_calm-chop-deep-drop-lift, 103-01.g2.d1.e2.c2_wide-single-down-day-lift | 0.74 | 9.4 |
| 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift | 103-01.g2.d1.e1_calm-chop-widening-two-day-lift | plan | confirmed (+3.65) | not profitable enough (failed: Calmar) | - | 7.d: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift, 103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide | 0.73 | 10.3 |
| 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift | 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift | missing-components | - | - | - | - | 0.13 | 0.8 |
| 103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide | 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift | plan | inconclusive (+1.50) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 103-01.g2.d1.e1.e1.d2.b1_wide-low-close-more-coins | 0.68 | 9.1 |

## Consumption
7 ideas, 4.90 USD, 59.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.70 | 3.4 |
| step4_backtest | 0.00 | 44.1 |
| step5_verdict | 1.07 | 3.2 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.38 | 0.8 |
| step7_7.d | 0.46 | 1.4 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 0.62 | 1.5 |
| step7_7.e | 0.43 | 1.2 |
| step7_7.c | 1.23 | 3.0 |
| similarity_check | 0.00 | 0.1 |
