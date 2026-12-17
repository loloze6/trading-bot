# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_quiet-hour-rise-reverses | - | plan | no effect (-0.99) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_quiet-hour-fall-rebounds, 133-01.c2_quiet-hour-move-fades-early | 2.03 | 24.7 |
| 133-02_quiet-hour-fall-rebounds | - | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | - | 0.42 | 24.2 |
| 133-03_thinner-hours-larger-reversal | - | plan | inconclusive (+4.63) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b1_thin-hour-falls-rebound; 7.g: 133-03.g1_day-turn-move-reverses, 133-03.g2_choppy-day-turn-move-reverses, 133-03.g3_quiet-day-move-continues | 1.22 | 28.6 |
| 133-03.b1_thin-hour-falls-rebound | 133-03_thinner-hours-larger-reversal | plan | confirmed (+10.68) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.g: 133-03.b1.g3_busy-hour-deep-fall-rebound | 0.68 | 26.8 |
| 133-03.b1.g3_busy-hour-deep-fall-rebound | 133-03.b1_thin-hour-falls-rebound | missing-components | - | - | - | - | - | 0.10 | 0.5 |
| 133-03.g1_day-turn-move-reverses | 133-03_thinner-hours-larger-reversal | plan | confirmed (+2.16) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.g: 133-03.g1.g2_calm-day-turn-move-reverses, 133-03.g1.g3_choppy-day-turn-move-reverses, 133-03.g1.g4_deep-night-move-reverses | 0.71 | 21.4 |
| 133-03.g1.g2_calm-day-turn-move-reverses | 133-03.g1_day-turn-move-reverses | plan | inconclusive (+1.23) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.g1.g2.b1_calm-day-turn-rise-reverses, 133-03.g1.g2.b2_calm-day-turn-fade-more-coins; 7.g: 133-03.g1.g2.g1_calm-day-turn-fall-rebounds, 133-03.g1.g2.g2_falling-calm-day-turn-rebound, 133-03.g1.g2.g3_post-fall-21h-utc-lift | 1.16 | 44.4 |
| 133-03.g1.g4_deep-night-move-reverses | 133-03.g1_day-turn-move-reverses | plan | confirmed (+3.12) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.g: 133-03.g1.g4.g1_deep-night-fall-day-rebound, 133-03.g1.g4.g2_choppy-night-move-day-reversal, 133-03.g1.g4.g3_european-morning-rise-continues | 0.77 | 22.3 |
| 133-03.g1.g4.g1_deep-night-fall-day-rebound | 133-03.g1.g4_deep-night-move-reverses | plan | inconclusive (+1.55) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.g1.g4.g1.b1_deep-night-fall-more-coins, 133-03.g1.g4.g1.b2_agitated-deep-night-fall-rebound; 7.g: 133-03.g1.g4.g1.g1_agitated-deep-night-fall-rebound | 2.83 | 24.6 |
| 133-03.g1.g4.g2_choppy-night-move-day-reversal | 133-03.g1.g4_deep-night-move-reverses | plan | confirmed (+2.49) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.d: 133-03.g1.g4.g2.d1_agitated-choppy-night-reversal, 133-03.g1.g4.g2.d2_choppy-night-fall-rebounds, 133-03.g1.g4.g2.d3_whole-night-move-slow-reversal; 7.g: 133-03.g1.g4.g2.g1_heavy-night-move-day-reversal, 133-03.g1.g4.g2.g2_falling-market-night-rally-fade | 1.40 | 33.3 |

## Consumption
10 ideas, 11.32 USD, 250.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.79 | 5.9 |
| step4_backtest | 0.00 | 214.2 |
| step5_verdict | 1.84 | 7.7 |
| step6_check | 0.00 | 3.7 |
| chart_files | 0.00 | 1.7 |
| step7_7.g | 3.57 | 10.0 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.b | 1.31 | 3.2 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.43 | 1.3 |
| step7_7.c | 0.38 | 1.2 |
| similarity_check | 0.00 | 1.8 |
