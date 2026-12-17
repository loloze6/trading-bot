# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 134-01_burst-rise-falls-back | - | plan | no effect (-0.20) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: no ideas: the theme's effect is not in the data. Across 24h, 48h and 120h, both sides, every regime and every coin, how a day's volume was spread across its hours did not separate moves that reverse from moves that continue (F1–F3). The only graded reaction found depends on the size of the day's fall, not on the shape of its volume (F4), and the burst subsets that look promising turn over by year and by detail (F5). | 0.92 | 26.7 |
| 134-02_burst-fall-rebounds | - | plan | no effect (-0.72) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 134-02.c1_evenly-spread-fall-rebounds, 134-02.c2_burst-rise-keeps-rising, 134-02.c3_burst-moves-continue-intraday | 0.74 | 25.8 |
| 134-03_spread-rise-continues | - | plan | no effect (+0.16) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 134-03.c1_spread-fall-rebounds-next-day, 134-03.c2_agitated-spread-fall-rebounds | 0.77 | 26.5 |
| 134-04_spread-fall-continues | - | plan | no effect (-0.39) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 134-04.c1_even-volume-fall-rebounds, 134-04.c2_even-fall-rebounds-uptrend; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.34 | 27.0 |
| 135-01_heavy-volume-fall-rebounds | - | plan | confirmed (+2.52) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.d: 135-01.d1_largest-heavy-falls-rebound, 135-01.d2_heavy-falls-rebound-in-declines; 7.g: 135-01.g1_extreme-heavy-fall-rebound | 1.18 | 27.5 |
| 135-01.d1_largest-heavy-falls-rebound | 135-01_heavy-volume-fall-rebounds | plan | no effect (+0.90) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 135-01.d1.c1_heavy-falls-rebound-next-day, 135-01.d1.c2_agitated-heavy-falls-rebound, 135-01.d1.c3_heavy-dips-in-uptrends-rebound | 0.75 | 25.2 |

## Consumption
6 ideas, 5.70 USD, 158.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.85 | 4.4 |
| step4_backtest | 0.00 | 138.7 |
| step5_verdict | 1.20 | 4.5 |
| step6_check | 0.00 | 0.7 |
| chart_files | 0.00 | 0.8 |
| step7_7.g | 0.86 | 2.2 |
| step7_7.b | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.47 | 1.4 |
| step7_7.c | 2.32 | 5.7 |
| similarity_check | 0.00 | 0.4 |
