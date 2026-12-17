# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_fitted-autocorrelation-next-day-forecast | - | plan | inconclusive (-1.31) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1_positive-autocorrelation-day-reverses | 0.70 | 14.5 |
| 133-02_positive-autocorrelation-continuation | - | plan | no effect (-1.71) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_positive-autocorrelation-day-reverses, 133-02.c2_positive-autocorrelation-down-day-rebound | 0.74 | 14.6 |
| 133-03_negative-autocorrelation-reversal | - | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01.b1_positive-autocorrelation-day-reverses | 133-01_fitted-autocorrelation-next-day-forecast | plan | no effect (+0.62) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.b1.c1_fitted-dependence-predicts-reversal, 133-01.b1.c2_rising-market-negative-correlation-follow-through; 7.g: no ideas: About 70 cells were read across the coefficient, the size of the move, volatility, regime, weekday, year, coin, window half and the book's extreme days. None stands out beyond chance for that many looks: the strongest has |t| 2.78, not clustered by day, and it is unstable by window. The one consistent pattern, the rebound after sharp falls in agitated markets, is already held on the regime map (falling agitated long). The brief's own claim, that the fitted coefficient's sign persists, shows no grading at all (F1), so its effect is not in the data. | 1.11 | 16.0 |

## Consumption
4 ideas, 2.63 USD, 45.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.45 | 2.2 |
| step4_backtest | 0.00 | 36.9 |
| step5_verdict | 0.59 | 2.0 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.40 | 1.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.80 | 1.9 |
| step7_7.b | 0.41 | 1.1 |
