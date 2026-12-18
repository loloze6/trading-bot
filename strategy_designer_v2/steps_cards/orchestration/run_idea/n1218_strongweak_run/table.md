# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_medium-lead-keeps-rising | - | plan | no effect (+0.81) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_one-week-lead-fades-back, 133-01.c2_two-week-laggard-catches-up | 0.69 | 3.9 |
| 133-02_medium-lag-keeps-falling | - | plan | no effect (+0.67) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_rising-market-relative-fade, 133-02.c2_choppy-laggard-keeps-falling | 0.85 | 6.4 |
| 133-03_top-gainer-rank-rises | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-04_bottom-loser-rank-falls | - | missing-components | - | - | - | - | - | 0.07 | 0.2 |
| 133-05_one-day-outrun-falls-back | - | plan | no effect (+0.72) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-05.c1_outrun-carries-in-up-market, 133-05.c2_falling-market-outrun-gives-back | 0.77 | 4.4 |
| 133-06_one-day-underrun-bounces-back | - | plan | inconclusive (+1.76) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-06.b1_underrun-bounce-wider-market, 133-06.b2_underrun-bounce-on-market-falls | 0.69 | 4.2 |
| 133-07_monthly-leader-rebalanced-down | - | plan | no effect (-0.81) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-07.c1_weekly-laggard-catches-up, 133-07.c2_rising-market-weekly-gap-reverts | 0.70 | 4.2 |
| 133-08_monthly-laggard-bought-back | - | plan | no effect (+0.30) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-08.c1_agitated-laggard-bought-back, 133-08.c2_calm-laggard-keeps-lagging, 133-08.c3_two-month-leader-gives-back, 133-08.c4_two-month-laggard-catches-up; 7.g: 133-08.g1_choppy-weekly-lead-given-back | 1.17 | 5.6 |
| 133-06.b1_underrun-bounce-wider-market | 133-06_one-day-underrun-bounces-back | plan | no effect (+0.88) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-06.b1.c1_down-day-laggard-next-day-bounce, 133-06.b1.c2_up-day-leader-carries-on, 133-06.b1.c3_choppy-agitated-laggard-bounce | 0.69 | 4.2 |
| 133-06.b2_underrun-bounce-on-market-falls | 133-06_one-day-underrun-bounces-back | plan | inconclusive (+1.08) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-06.b2.b1_next-day-underrun-bounce-falling-market, 133-06.b2.b2_agitated-underrun-next-day-bounce; 7.g: no ideas: The tested underrun bounce is too small and too uncertain to cover the cost of a trade (F1). The one pattern of size, the 20-day laggards' rebound in agitated markets (F2, F4), is the whole market's own rise rather than a move against the other coins (F3), and it rests on one year among about 150 cells examined. The other angles I looked at (other lead lengths, the market's 1-day move, weekday, regime, the book by regime) showed nothing graded beyond chance (F5, F6). | 1.24 | 6.1 |
| 133-06.b2.b1_next-day-underrun-bounce-falling-market | 133-06.b2_underrun-bounce-on-market-falls | plan | inconclusive (+1.78) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-06.b2.b1.b1_underrun-bounce-more-coins, 133-06.b2.b1.b2_agitated-underrun-next-day-bounce, 133-06.b2.b1.b3_crash-day-laggard-next-day-bounce; 7.g: 133-06.b2.b1.g1_laggard-rebound-after-deep-market-fall | 1.57 | 6.9 |

## Consumption
11 ideas, 8.51 USD, 46.3 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.09 | 4.9 |
| step4_backtest | 0.00 | 20.7 |
| step5_verdict | 1.75 | 5.2 |
| step6_check | 0.00 | 0.6 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 1.53 | 3.8 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.b | 1.44 | 3.4 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.c | 2.70 | 7.1 |
