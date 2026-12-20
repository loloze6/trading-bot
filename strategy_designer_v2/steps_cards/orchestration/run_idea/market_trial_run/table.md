# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_coin-ahead-of-the-market-keeps-its-lead | - | plan | inconclusive (+1.20) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1_lead-persists-wider-coin-set; 7.g: no ideas: I looked at leads over 3, 5, 10, 20 and 60 days, at volatility levels, the nine regimes, coins, years, weekdays and the book's regimes. The 20-day lead's effect is not in folds B and C in any regime. The only patterns near significance (F3: a 5-day relative reversal, t 1.90, with coin and year signs split; F6: high-volatility laggards, t -1.98, not graded) do not stand out from chance after this many tests. The weekday effect (F4) is an ungraded calendar condition that the map already holds. | 2.42 | 20.9 |

## Consumption
1 ideas, 2.42 USD, 20.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.32 | 0.5 |
| step4_backtest | 0.00 | 17.7 |
| step5_verdict | 0.18 | 0.6 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.c | 0.00 | 0.0 |
| step7_7.b | 0.50 | 0.9 |
| step7_7.g | 0.43 | 1.2 |
