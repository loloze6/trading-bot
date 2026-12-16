# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 133-01_down-day-volume-share-fall | - | plan | no effect (+0.69) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 133-01.c1_down-volume-share-three-day-fall | 2.03 | 11.5 |
| 133-02_down-day-volume-weight-fall | - | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-02.b1_down-volume-skew-more-coins | 0.64 | 13.3 |
| 133-03_shift-to-down-volume-fall | - | missing-components | - | - | - | - | 0.08 | 0.3 |
| 133-04_absorbed-supply-drift-fall | - | plan | inconclusive (-1.64) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-04.b1_down-volume-share-ten-day-fall, 133-04.b2_down-volume-share-five-day-fall | 0.67 | 12.6 |
| 126-02.e3.e1.e1_light-volume-rise-fades | 126-02.e3.e1_heavy-day-move-size-continues | untestable | - | - | - | - | 0.07 | 0.2 |
| 133-02.b1_down-volume-skew-more-coins | 133-02_down-day-volume-weight-fall | plan | inconclusive (+1.31) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The test already used all the data available (F1), and the explore half shows no part of it where the effect is clearly present: no skew quintile, horizon, prior-return tercile or sizable coin reaches t 2 with enough cases (F2 to F6). On this data the theme's effect is not in the data beyond a weak, uncertain lean. | 0.66 | 12.0 |
| 133-04.b1_down-volume-share-ten-day-fall | 133-04_absorbed-supply-drift-fall | plan | inconclusive (-1.58) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-04.b1.b1_down-volume-share-more-coins | 0.52 | 11.6 |
| 133-04.b2_down-volume-share-five-day-fall | 133-04_absorbed-supply-drift-fall | plan | inconclusive (+3.14) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-04.b2.b1_down-volume-share-more-coins, 133-04.b2.b2_down-volume-share-ten-day-fall; 7.g: no ideas: The one pattern that stands out (F1, F2: rising calm coins far below their recent high keep falling, near it keep rising) is already held on the rising calm short side by the map's nearness-to-high strategies, and its short half alone is not significant. The brief's down-volume share (F3) and every other angle looked at (F4, F5) cannot be told from chance. | 1.29 | 12.7 |

## Consumption
8 ideas, 5.96 USD, 74.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.88 | 2.6 |
| step4_backtest | 0.00 | 61.2 |
| step5_verdict | 1.19 | 3.7 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.56 | 1.0 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 1.80 | 4.3 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 0.53 | 1.0 |
