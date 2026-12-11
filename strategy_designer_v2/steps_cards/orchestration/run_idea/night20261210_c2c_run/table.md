# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 048-01_falling-agitated-wide-rise-giveback | - | plan | no effect (+0.37) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In falling agitated markets, up days, and the largest, widest up days among them, were followed by more rise over 1 to 5 days, with no graded fall at any horizon, coin or window (F2, F3, F5). The only negative pockets are tiny and not significant (F4), so the short side of this theme's effect is not in the data. | 0.64 | 10.4 |
| 086-01_upper-shadow-further-fall | - | plan | confirmed (-3.10) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | - | 0.25 | 9.4 |
| 122-01_depth-below-mean-weekly-drift | - | plan | inconclusive (+1.11) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. In a falling agitated market the coins rose over the following week rather than kept falling (F2, F3), no depth, coin, window or recent-move subset shows a decline that can be told from zero (F4, F5), and the tested idea's size is zero (F1). | 0.60 | 9.4 |
| 123-01_lower-highs-run-weekly-fall | - | missing-components | - | - | - | - | 0.06 | 0.1 |
| 086-02_rejected-rise-share-fall | - | plan | no effect (+2.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In falling agitated markets the coins tested rebounded over 1 to 10 days whatever share of the day's rise was given back or however long the upper shadow (F1 to F5). The rejected-rise share showed no consistent gradient across the data (F4), and no part of it gave a short-side fall a trader could act on, so the theme's effect is not in the data. | 0.62 | 10.1 |

## Consumption
5 ideas, 2.17 USD, 39.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.38 | 1.4 |
| step4_backtest | 0.00 | 33.2 |
| step5_verdict | 0.69 | 1.9 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.35 | 0.8 |
| step7_7.c | 0.76 | 1.8 |
| similarity_check | 0.00 | 0.1 |
