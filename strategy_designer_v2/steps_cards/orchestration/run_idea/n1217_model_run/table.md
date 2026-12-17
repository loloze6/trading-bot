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

## Consumption
13 ideas, 14.32 USD, 217.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.65 | 6.6 |
| step4_backtest | 0.00 | 135.9 |
| step5_verdict | 2.60 | 8.8 |
| step6_check | 0.00 | 0.9 |
| chart_files | 0.00 | 0.3 |
| step7_7.g | 4.02 | 9.4 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.93 | 2.2 |
| step7_7.e | 0.61 | 1.3 |
| step7_7.c | 1.83 | 4.6 |
| step7_7.b | 1.68 | 4.2 |
| similarity_check | 0.00 | 0.5 |
| common_record | 0.00 | 34.8 |
| portfolio_update | 0.00 | 7.9 |
