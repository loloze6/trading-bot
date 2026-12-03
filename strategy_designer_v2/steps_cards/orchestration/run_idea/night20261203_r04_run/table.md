# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 096-01_close-near-mean-from-below | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.a: no ideas: The idea could not be observed because the config's short-only cap zeroes its graded component, which leaves 0 stronger-half cases; the data is not the cause. The plan needs 30 cases per half (60 in total) and the data already gave 1,146 grid cases on 12 coins. More coins, folds or another bar size (of the brief's coins only BTC, ADA, XMR, AAVE, DOGE, XRP, INJ and LTC are available) would still give 0 stronger-half cases until step 3 rebuilds the forecast so that closeness to the mean grades the short. | 0.88 | 8.6 |
| 060-02_falling-calm-low-to-close-fade | - | plan | no effect (-0.15) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 060-02.c1_close-location-next-day-fade | 0.67 | 8.6 |

## Consumption
2 ideas, 1.55 USD, 17.2 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.22 | 1.3 |
| step4_backtest | 0.00 | 12.3 |
| step5_verdict | 0.35 | 1.1 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.40 | 1.1 |
| step7_7.a | 0.58 | 1.2 |
