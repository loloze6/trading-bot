# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_lag-market-day-rebounds | - | plan | no effect (+0.77) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_lag-rebounds-next-day, 133-01.c2_market-day-gives-back | 0.82 | 14.4 |
| 133-02_outrun-market-day-falls-back | - | plan | no effect (-0.81) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_market-down-day-rebounds | 0.67 | 14.2 |
| 133-03_rank-drop-day-rebounds | - | plan | no effect (-0.40) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_rank-jump-up-gives-back, 133-03.c2_choppy-top-place-fades, 133-03.c3_rank-collapse-keeps-falling | 1.91 | 14.2 |
| 133-04_rank-jump-day-falls-back | - | plan | no effect (+0.51) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-04.c1_rank-drop-keeps-falling; 7.g: 133-04.g1_rank-collapse-keeps-falling | 1.38 | 15.6 |
| 133-04.g1_rank-collapse-keeps-falling | 133-04_rank-jump-day-falls-back | plan | no effect (+0.41) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-04.g1.c1_rank-jump-gives-back, 133-04.g1.c2_rank-change-reverses-ten-days; 7.g: no ideas: Across about 80 groupings, the only graded pattern is the 5-day return continuing over 3 days (F4, t 2.6). That does not stand out against so many looks. It is off the brief's theme of a gap from the market, and a short-horizon continuation in every regime is already held many times on the map's 82 long all-regime books. The rank-collapse situation itself, its grading and the brief's reversal show nothing beyond chance (F1–F3). | 2.55 | 15.1 |
| 133-01.c1_lag-rebounds-next-day | 133-01_lag-market-day-rebounds | plan | confirmed (+2.53) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.d: 133-01.c1.d1_rising-market-lag-rebounds-next-day; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.29 | 15.2 |
| 133-01.c1.d1_rising-market-lag-rebounds-next-day | 133-01.c1_lag-rebounds-next-day | plan | inconclusive (+1.51) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.d1.b1_market-lag-rebound-more-coins, 133-01.c1.d1.b2_lag-on-market-down-days; 7.g: 133-01.c1.d1.g1_agitated-market-lag-rebounds, 133-01.c1.d1.g2_agitated-down-day-overshoot-rebounds | 1.63 | 15.0 |
| 133-01.c1.d1.b1_market-lag-rebound-more-coins | 133-01.c1.d1_rising-market-lag-rebounds-next-day | plan | inconclusive (+1.51) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.d1.b1.b1_lag-on-market-down-days; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.13 | 14.3 |
| 133-01.c1.d1.b2_lag-on-market-down-days | 133-01.c1.d1_rising-market-lag-rebounds-next-day | plan | inconclusive (+1.39) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.d1.b2.b1_lag-reversal-more-coins; 7.g: 133-01.c1.d1.b2.g1_agitated-market-down-lag-rebound | 1.04 | 13.1 |
| 134-01_market-fall-day-rebounds-next | - | plan | inconclusive (+1.51) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 134-01.b1_agitated-market-fall-rebounds, 134-01.b2_market-fall-rebound-wider-coins; 7.g: 134-01.g1_agitated-bear-market-fall-rebound | 1.44 | 14.9 |
| 134-01.b1_agitated-market-fall-rebounds | 134-01_market-fall-day-rebounds-next | plan | no effect (+0.75) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 134-01.b1.c1_calm-market-fall-continues, 134-01.b1.c2_falling-agitated-fall-rebounds; 7.g: 134-01.b1.g1_choppy-market-fall-two-day-rebound, 134-01.b1.g2_falling-agitated-market-fall-rebound | 1.24 | 13.3 |
| 134-01.b2_market-fall-rebound-wider-coins | 134-01_market-fall-day-rebounds-next | plan | inconclusive (+1.51) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 134-01.b2.b1_agitated-market-fall-next-day-rebound; 7.g: no ideas: I looked at the market's and the coin's own moves, the coin's move against the market, regimes, weekday, volatility, year, 1-, 3- and 5-day horizons and the book's extreme days, and no pattern reaches t 2. The strongest, the agitated-regime and deepest-fall rebounds at t 1.7 to 1.9, are variants of the tested idea that do not stand out over that many angles. | 1.03 | 14.5 |
| 134-02_held-up-coin-market-rebound | - | plan | no effect (-0.06) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 134-02.c1_agitated-market-fall-next-day-rebound, 134-02.c2_market-fall-depth-next-day-rebound; 7.g: 134-02.g1_agitated-market-fall-rebound | 1.26 | 14.3 |

## Consumption
13 ideas, 17.39 USD, 188.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.78 | 6.2 |
| step4_backtest | 0.00 | 144.7 |
| step5_verdict | 2.59 | 7.8 |
| step6_check | 0.00 | 1.0 |
| chart_files | 0.00 | 0.3 |
| step7_7.g | 4.57 | 11.8 |
| step7_7.b | 2.42 | 5.8 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.d | 0.59 | 1.5 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.c | 3.45 | 8.4 |
| similarity_check | 0.00 | 0.2 |
