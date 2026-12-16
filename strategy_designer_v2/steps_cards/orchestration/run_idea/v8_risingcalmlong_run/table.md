# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 133-01_up-day-volume-share-rise | - | plan | inconclusive (+1.33) | profitable enough | - | 7.b: 133-01.b1_up-volume-share-more-coins; 7.e: 133-01.e1_up-day-volume-intensity-tilt, 133-01.e2_up-volume-share-ten-days | 1.18 | 13.5 |
| 133-02_up-versus-down-day-volume | - | plan | inconclusive (+1.90) | profitable enough | - | 7.b: 133-02.b1_up-day-volume-lean-more-coins; 7.e: 133-02.e1_volume-lean-next-day-drift, 133-02.e2_volume-lean-three-day-drift | 1.18 | 13.5 |
| 133-01.e1_up-day-volume-intensity-tilt | 133-01_up-day-volume-share-rise | plan | confirmed (+2.34) | profitable enough | - | - | 0.26 | 33.0 |
| 133-02.e1_volume-lean-next-day-drift | 133-02_up-versus-down-day-volume | plan | confirmed (+2.05) | profitable enough | - | - | 0.26 | 33.4 |
| 133-01.e2_up-volume-share-ten-days | 133-01_up-day-volume-share-rise | plan | inconclusive (+1.81) | profitable enough | - | 7.b: 133-01.e2.b1_up-volume-share-more-coins; 7.e: 133-01.e2.e1_quietest-coins-rise-most | 1.07 | 12.8 |
| 133-02.e2_volume-lean-three-day-drift | 133-02_up-versus-down-day-volume | plan | inconclusive (+1.88) | profitable enough | - | 7.b: 133-02.e2.b1_volume-lean-more-coins; 7.e: 133-02.e2.e1_volume-lean-ten-day-drift, 133-02.e2.e2_volume-backed-rise-continues, 133-02.e2.e3_heavy-down-day-absorbed | 1.09 | 13.5 |
| 133-01.e2.e1_quietest-coins-rise-most | 133-01.e2_up-volume-share-ten-days | plan | no effect (-0.46) | profitable enough | - | 7.c: 133-01.e2.e1.c1_up-day-volume-lean-beyond-path, 133-01.e2.e1.c2_up-volume-share-predicts-rise; 7.e: 133-01.e2.e1.e1_young-calm-uptrend-continues | 1.14 | 13.3 |
| 133-02.e2.e1_volume-lean-ten-day-drift | 133-02.e2_volume-lean-three-day-drift | plan | confirmed (+2.34) | profitable enough | - | - | 0.26 | 32.6 |
| 133-02.e2.e2_volume-backed-rise-continues | 133-02.e2_volume-lean-three-day-drift | plan | confirmed (+2.39) | profitable enough | - | - | 0.30 | 32.4 |
| 133-03_up-volume-share-shift-rise | - | plan | no effect (+0.47) | profitable enough | - | 7.c: 133-03.c1_up-day-volume-weight-lean, 133-03.c2_up-volume-weight-short-horizon; 7.e: 133-03.e1_up-volume-shift-ten-day-rise, 133-03.e2_extreme-up-volume-shift-rise, 133-03.e3_absorbed-down-volume-shift-rise | 2.67 | 14.8 |
| 133-03.e1_up-volume-shift-ten-day-rise | 133-03_up-volume-share-shift-rise | plan | inconclusive (+1.28) | profitable enough | - | 7.b: 133-03.e1.b1_up-volume-shift-more-coins; 7.e: no ideas: The book earns from swing-scaled continuation of a calm rise, already listed several times in the rising calm long cell (107-01.e2.e1, 058-03.e1, 107-03.e1.e1.e1). The brief's volume lean adds nothing once that price path is known (F3), which is the brief's own stated condition for the theory being wrong, so neither an on-theme repair nor a new discovery is supported. | 1.26 | 13.1 |
| 133-03.e2_extreme-up-volume-shift-rise | 133-03_up-volume-share-shift-rise | plan | no effect (+0.28) | profitable enough | - | 7.c: 133-03.e2.c1_extreme-up-volume-shift-short-horizon, 133-03.e2.c2_up-day-volume-share-level; 7.e: 133-03.e2.e1_up-volume-share-ten-day-rise, 133-03.e2.e2_up-volume-excess-over-up-days | 1.16 | 13.7 |
| 133-03.e3_absorbed-down-volume-shift-rise | 133-03_up-volume-share-shift-rise | plan | no effect (-0.93) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.c: 133-03.e3.c1_up-day-volume-share-drift, 133-03.e3.c2_up-volume-shift-next-day | 0.68 | 11.9 |
| 133-03.e2.e1_up-volume-share-ten-day-rise | 133-03.e2_extreme-up-volume-shift-rise | plan | inconclusive (+1.39) | profitable enough | - | 7.b: 133-03.e2.e1.b1_up-volume-share-more-coins, 133-03.e2.e1.b2_up-volume-share-three-day-rise; 7.e: 133-03.e2.e1.e1_unusual-up-volume-share-short-lift, 133-03.e2.e1.e2_volume-weighted-up-day-lean | 1.07 | 13.3 |
| 133-03.e2.e2_up-volume-excess-over-up-days | 133-03.e2_extreme-up-volume-shift-rise | plan | inconclusive (+1.38) | profitable enough | - | 7.b: 133-03.e2.e2.b1_up-volume-excess-more-coins; 7.e: 133-03.e2.e2.e1_twenty-day-volume-lean | 0.99 | 13.1 |
| 133-02.e2.e3_heavy-down-day-absorbed | 133-02.e2_volume-lean-three-day-drift | plan | no effect (+0.43) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.c: 133-02.e2.e3.c1_up-day-volume-share-leads, 133-02.e2.e3.c2_heavy-up-day-continues | 0.71 | 12.4 |
| 107-03.e1.e3.e1_swing-counted-calm-climb | 107-03.e1.e3_very-smooth-climbers-lead | plan | inconclusive (+1.38) | profitable enough | - | 7.b: 107-03.e1.e3.e1.b1_swing-counted-climb-more-coins; 7.e: 107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb | 1.16 | 13.3 |
| 133-03.e2.e1.e1_unusual-up-volume-share-short-lift | 133-03.e2.e1_up-volume-share-ten-day-rise | plan | confirmed (+2.42) | profitable enough | - | - | 0.26 | 33.9 |
| 133-01.e2.e1.e1_young-calm-uptrend-continues | 133-01.e2.e1_quietest-coins-rise-most | plan | no effect (+0.05) | profitable enough | - | 7.c: 133-01.e2.e1.e1.c1_up-day-volume-excess-short-horizon, 133-01.e2.e1.e1.c2_up-day-volume-lean-continues, 133-01.e2.e1.e1.c3_five-day-volume-lean-three-days; 7.e: no ideas: The book earns the coin's drift in rising calm (F1), carried by a few 2020 days (F2, F3), and its only timing is the swing-scaled recent-rise continuation the map already holds (F6). Neither the uptrend's age (F4) nor the brief's volume lean once price is known (F5) leaves an effect worth a new test. | 2.76 | 15.0 |
| 107-03.e1.e3.e2_smooth-climb-ten-day | 107-03.e1.e3_very-smooth-climbers-lead | plan | inconclusive (+1.01) | profitable enough | - | 7.b: 107-03.e1.e3.e2.b1_smooth-climb-more-coins; 7.e: 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day, 107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day | 0.93 | 13.0 |
| 126-02.e3.e1.e2_up-day-volume-graded-continuation | 126-02.e3.e1_heavy-day-move-size-continues | plan | inconclusive (+2.28) | profitable enough | - | 7.b: 126-02.e3.e1.e2.b1_volume-burst-all-coins; 7.e: 126-02.e3.e1.e2.e1_volume-burst-next-day-lift, 126-02.e3.e1.e2.e2_volume-burst-three-day-lift | 0.97 | 13.3 |
| 107-02.e2.e1.e1.e1_calm-twenty-day-straightness | 107-02.e2.e1.e1_calm-rise-path-efficiency | plan | confirmed (+2.08) | profitable enough | - | - | 0.29 | 37.8 |
| 107-02.e2.e2.e1.e1_quiet-swing-month-rise | 107-02.e2.e2.e1_quiet-recent-swing-short-rise | plan | mismatch | profitable enough | - | 7.e: 107-02.e2.e2.e1.e1.e1_quietest-month-calm-rise, 107-02.e2.e2.e1.e1.e2_low-recent-swing-lifts | 0.90 | 14.3 |
| 107-03.e1.e3.e1.e1_absolute-swing-count-calm-climb | 107-03.e1.e3.e1_swing-counted-calm-climb | plan | no effect (+0.70) | profitable enough | - | 7.c: 107-03.e1.e3.e1.e1.c1_swings-spanned-20-day-horizon, 107-03.e1.e3.e1.e1.c2_quiet-climb-continues-longer, 107-03.e1.e3.e1.e1.c3_young-calm-climb-continues; 7.e: 107-03.e1.e3.e1.e1.e1_steadiness-high-against-own-history, 107-03.e1.e3.e1.e1.e2_relative-steadiness-next-day-lift | 1.26 | 15.4 |
| 107-03.e1.e3.e2.e1_above-pace-calm-rise-five-day | 107-03.e1.e3.e2_smooth-climb-ten-day | plan | inconclusive (+1.00) | profitable enough | - | 7.b: 107-03.e1.e3.e2.e1.b1_above-pace-calm-rise-more-coins; 7.e: 107-03.e1.e3.e2.e1.e1_small-steps-rise-continues | 1.12 | 15.2 |
| 126-02.e3.e1.e2.e1_volume-burst-next-day-lift | 126-02.e3.e1.e2_up-day-volume-graded-continuation | plan | confirmed (+4.71) | profitable enough | - | - | 0.28 | 37.7 |
| 133-03.e2.e2.e1_twenty-day-volume-lean | 133-03.e2.e2_up-volume-excess-over-up-days | plan | no effect (+0.94) | profitable enough | - | 7.c: 133-03.e2.e2.e1.c1_raw-volume-lean-ten-days, 133-03.e2.e2.e1.c2_usual-lean-volume-ten-days; 7.e: 133-03.e2.e2.e1.e1_raw-up-volume-lean-ten-days, 133-03.e2.e2.e1.e2_lean-versus-usual-ten-days | 2.73 | 17.8 |
| 133-03.e2.e1.e2_volume-weighted-up-day-lean | 133-03.e2.e1_up-volume-share-ten-day-rise | plan | inconclusive (+1.62) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.b: 133-03.e2.e1.e2.b1_volume-weighted-up-day-lean-more-coins, 133-03.e2.e1.e2.b2_up-day-volume-lean-20-days | 0.73 | 15.2 |
| 107-02.e2.e1.e1.e2_straight-climb-week-continuation | 107-02.e2.e1.e1_calm-rise-path-efficiency | plan | no effect (+0.64) | profitable enough | - | 7.c: 107-02.e2.e1.e1.e2.c1_swing-scaled-climb-continues, 107-02.e2.e1.e1.e2.c2_straight-climb-two-weeks; 7.e: 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation, 107-02.e2.e1.e1.e2.e2_steadiness-beyond-rise-size | 1.19 | 15.4 |
| 107-02.e2.e2.e1.e2_quiet-unstretched-calm-rise | 107-02.e2.e2.e1_quiet-recent-swing-short-rise | plan | no effect (-0.74) | profitable enough | - | 7.c: 107-02.e2.e2.e1.e2.c1_steady-climb-continues, 107-02.e2.e2.e1.e2.c2_quiet-coins-rise-more; 7.e: 107-02.e2.e2.e1.e2.e1_quiet-days-calm-rise | 1.11 | 16.2 |
| 107-03.e1.e3.e2.e2_above-pace-calm-rise-next-day | 107-03.e1.e3.e2_smooth-climb-ten-day | plan | no effect (+0.25) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 107-03.e1.e3.e2.e2.c1_swing-scaled-rise-five-days, 107-03.e1.e3.e2.e2.c2_above-pace-rise-five-days | 0.69 | 12.5 |
| 126-02.e3.e1.e2.e2_volume-burst-three-day-lift | 126-02.e3.e1.e2_up-day-volume-graded-continuation | plan | inconclusive (+1.97) | profitable enough | - | 7.b: 126-02.e3.e1.e2.e2.b1_volume-burst-wider-coin-set; 7.e: 126-02.e3.e1.e2.e2.e1_volume-backed-big-up-day, 126-02.e3.e1.e2.e2.e2_volume-burst-five-day-lift | 1.04 | 15.8 |
| 133-03.e2.e2.e1.e2_lean-versus-usual-ten-days | 133-03.e2.e2.e1_twenty-day-volume-lean | plan | confirmed (+2.84) | profitable enough | - | - | 0.28 | 48.3 |
| 107-02.e2.e1.e1.e2.e1_absolute-straightness-ten-day-continuation | 107-02.e2.e1.e1.e2_straight-climb-week-continuation | plan | inconclusive (+1.53) | profitable enough | - | 7.b: 107-02.e2.e1.e1.e2.e1.b1_straightness-continuation-more-coins; 7.e: 107-02.e2.e1.e1.e2.e1.e1_straight-climb-five-day-continuation | 2.52 | 14.9 |

## Consumption
34 ideas, 35.53 USD, 655.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 8.62 | 16.6 |
| step4_backtest | 0.00 | 379.1 |
| step5_verdict | 6.44 | 19.6 |
| step6_check | 0.00 | 1.5 |
| chart_files | 0.00 | 0.7 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.c | 4.85 | 10.8 |
| step7_7.d | 0.00 | 0.4 |
| step7_7.a | 0.00 | 0.4 |
| step7_7.b | 4.91 | 10.3 |
| step7_7.e | 10.70 | 25.3 |
| common_record | 0.00 | 159.7 |
| similarity_check | 0.00 | 0.9 |
| portfolio_update | 0.00 | 30.2 |
