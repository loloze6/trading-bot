# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_fitted-autocorrelation-next-day-forecast | - | plan | inconclusive (-1.31) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1_positive-autocorrelation-day-reverses | 0.70 | 14.5 |
| 133-02_positive-autocorrelation-continuation | - | plan | no effect (-1.71) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_positive-autocorrelation-day-reverses, 133-02.c2_positive-autocorrelation-down-day-rebound | 0.74 | 14.6 |
| 133-01.b1_positive-autocorrelation-day-reverses | 133-01_fitted-autocorrelation-next-day-forecast | plan | no effect (+0.62) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.b1.c1_fitted-dependence-predicts-reversal, 133-01.b1.c2_rising-market-negative-correlation-follow-through; 7.g: no ideas: About 70 cells were read across the coefficient, the size of the move, volatility, regime, weekday, year, coin, window half and the book's extreme days. None stands out beyond chance for that many looks: the strongest has |t| 2.78, not clustered by day, and it is unstable by window. The one consistent pattern, the rebound after sharp falls in agitated markets, is already held on the regime map (falling agitated long). The brief's own claim, that the fitted coefficient's sign persists, shows no grading at all (F1), so its effect is not in the data. | 1.11 | 16.0 |
| 133-02.c1_positive-autocorrelation-day-reverses | 133-02_positive-autocorrelation-continuation | plan | no effect (-0.09) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1.c1_fitted-autocorrelation-flips-next-day, 133-02.c1.c2_falling-market-positive-autocorrelation-fade, 133-02.c1.c3_positive-autocorrelation-three-day-reversal; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.16 | 13.4 |
| 134-01_absolute-shock-next-day-premium | - | plan | confirmed (+2.71) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.d: 134-01.d1_rising-market-shock-next-day-premium, 134-01.d2_choppy-market-shock-next-day-premium; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.30 | 13.6 |
| 134-01.d1_rising-market-shock-next-day-premium | 134-01_absolute-shock-next-day-premium | plan | inconclusive (+2.17) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 134-01.d1.b1_shock-premium-more-coins; 7.g: 134-01.d1.g1_rising-market-up-shock-continuation, 134-01.d1.g2_choppy-market-down-shock-rebound | 1.32 | 13.8 |
| 135-01_rising-market-shock-next-rise | - | plan | confirmed (+2.55) | profitable enough | not judged: the run serves no need | - | 7.g: 135-01.g2_rising-market-up-shock-follow | 0.90 | 34.2 |
| 136-01_choppy-market-fall-rebound | - | plan | confirmed (+2.36) | not profitable enough (failed: Sharpe minus holding's Sharpe) | not judged: the run serves no need | - | 7.d: 136-01.d1_agitated-choppy-fall-rebound; 7.g: 136-01.g1_choppy-agitated-scaled-fall-rebound | 1.08 | 13.3 |
| 136-01.d1_agitated-choppy-fall-rebound | 136-01_choppy-market-fall-rebound | plan | inconclusive (+1.91) | not profitable enough (failed: Sharpe minus holding's Sharpe) | not judged: the run serves no need | - | 7.b: 136-01.d1.b1_choppy-agitated-rebound-more-coins; 7.g: no ideas: About 60 cells were read across falls, rises, multi-day stretches, volatility, close location, weekday and the book's days, and none reaches t 2; the strongest patterns (F5, F6) repeat cells the map already holds, so no pattern stands out enough to propose. | 0.96 | 11.9 |
| 133-03_negative-autocorrelation-reversal | - | plan | no effect (+0.73) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_positive-autocorrelation-falling-reversal, 133-03.c2_positive-autocorrelation-next-day-reversal; 7.g: 133-03.g1_choppy-market-fall-rebounds | 2.61 | 14.2 |
| 136-01.g1_choppy-agitated-scaled-fall-rebound | 136-01_choppy-market-fall-rebound | plan | inconclusive (+1.67) | profitable enough | not judged: the run serves no need | - | 7.b: 136-01.g1.b1_choppy-agitated-fall-rebound; 7.e: 136-01.g1.e1_choppy-agitated-next-day-rebound, 136-01.g1.e2_convex-scaled-fall-rebound; 7.g: 136-01.g1.g1_choppy-scaled-fall-rebound, 136-01.g1.g2_choppy-agitated-next-day-rebound | 1.59 | 14.9 |
| 136-01.g1.e1_choppy-agitated-next-day-rebound | 136-01.g1_choppy-agitated-scaled-fall-rebound | plan | inconclusive (+1.61) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 136-01.g1.e1.b1_choppy-agitated-rebound-more-coins | 0.51 | 11.3 |
| 136-01.g1.e2_convex-scaled-fall-rebound | 136-01.g1_choppy-agitated-scaled-fall-rebound | plan | confirmed (+2.11) | profitable enough | not judged: the run serves no need | - | - | 0.33 | 31.7 |
| 133-03.g1_choppy-market-fall-rebounds | 133-03_negative-autocorrelation-reversal | plan | inconclusive (+1.69) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.g1.b1_choppy-fall-rebound-more-coins; 7.g: 0 ideas, 3 discoveries (2 explorations) | 2.66 | 14.6 |
| 133-03.g1.b1_choppy-fall-rebound-more-coins | 133-03.g1_choppy-market-fall-rebounds | plan | confirmed (+2.15) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.d: 133-03.g1.b1.d1_agitated-choppy-fall-rebound, 133-03.g1.b1.d2_deep-choppy-fall-rebound, 133-03.g1.b1.d3_deep-agitated-choppy-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.23 | 14.4 |
| 133-03.g1.b1.d1_agitated-choppy-fall-rebound | 133-03.g1.b1_choppy-fall-rebound-more-coins | plan | inconclusive (+1.26) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.g1.b1.d1.b1_agitated-choppy-fall-rebound, 133-03.g1.b1.d1.b2_deepest-choppy-falls-rebound | 0.65 | 12.8 |
| 133-03.g1.b1.d2_deep-choppy-fall-rebound | 133-03.g1.b1_choppy-fall-rebound-more-coins | plan | inconclusive (+1.67) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.g1.b1.d2.b1_deep-choppy-fall-more-coins | 0.51 | 13.6 |
| 133-03.g1.b1.d3_deep-agitated-choppy-rebound | 133-03.g1.b1_choppy-fall-rebound-more-coins | plan | inconclusive (+1.21) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.g1.b1.d3.b1_deep-choppy-agitated-rebound-more-coins, 133-03.g1.b1.d3.b2_deep-agitated-fall-rebound; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.13 | 14.6 |
| 138-01_choppy-fall-volume-compound-rebound | - | plan | no effect (+3.22) | profitable enough | not judged: the run serves no need | - | 7.c: 138-01.c1_choppy-compound-rebound-next-day, 138-01.c2_choppy-agitated-heavy-fall-rebound, 138-01.c3_choppy-fall-plus-volume-rebound; 7.e: 138-01.e1_choppy-heavy-volume-fall-size-rebound; 7.g: 138-01.g1_agitated-chop-volume-fall-rebound | 1.76 | 16.5 |
| 138-02_choppy-heavy-volume-fall-rebound | - | plan | confirmed (+3.83) | profitable enough | not judged: the run serves no need | - | - | 0.29 | 37.7 |
| 138-01.e1_choppy-heavy-volume-fall-size-rebound | 138-01_choppy-fall-volume-compound-rebound | plan | inconclusive (+1.74) | profitable enough | not judged: the run serves no need | - | 7.b: 138-01.e1.b1_heavy-volume-fall-rebound-more-coins, 138-01.e1.b2_choppy-fall-size-plus-volume; 7.e: 138-01.e1.e1_choppy-volume-graded-fall-rebound, 138-01.e1.e2_choppy-fall-times-volume-rebound | 2.65 | 13.0 |
| 138-01.e1.e1_choppy-volume-graded-fall-rebound | 138-01.e1_choppy-heavy-volume-fall-size-rebound | plan | confirmed (+3.21) | profitable enough | not judged: the run serves no need | - | - | 0.29 | 32.0 |

## Consumption
22 ideas, 25.50 USD, 386.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 5.91 | 9.9 |
| step4_backtest | 0.00 | 235.2 |
| step5_verdict | 4.34 | 14.4 |
| step6_check | 0.00 | 1.4 |
| chart_files | 0.00 | 0.5 |
| step7_7.g | 5.97 | 13.9 |
| step7_7.a | 0.00 | 0.3 |
| step7_7.d | 1.47 | 3.4 |
| step7_7.e | 1.87 | 3.9 |
| step7_7.c | 2.24 | 5.7 |
| step7_7.b | 3.69 | 9.1 |
| similarity_check | 0.00 | 1.0 |
| common_record | 0.00 | 74.3 |
| portfolio_update | 0.00 | 13.8 |
