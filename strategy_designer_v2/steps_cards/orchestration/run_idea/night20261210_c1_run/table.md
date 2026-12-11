# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 122-01_falling-market-weakness-continues | - | plan | no effect (+0.19) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-01.c1_calm-falling-weakness-continues | 1.91 | 12.1 |
| 122-02_falling-market-drawdown-extends | - | plan | no effect (-0.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-02.c1_calm-falling-drawdown-extends, 122-02.c2_calm-bear-weakness-continues, 122-02.c3_agitated-bear-weakness-rebounds | 0.63 | 12.5 |
| 122-03_falling-market-persistent-selling | - | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | 7.a: 122-03.a1_persistent-selling-forecast-rebuilt; 7.g: no ideas: The idea was never traded because its component never went below 0 (F1), and when recomputed from the closes neither the down-day share nor the 20-day return predicts further falls in the falling regime (F2–F5). The one slope past t 2 (F6) does not stand out against the 36 angles read, and the deep-fall rebound (F5, F7) is already held on the map in falling agitated. The test itself needs repairing (a down-day share that can produce a short) before the theme can be judged. | 1.56 | 13.6 |
| 122-03.a1_persistent-selling-forecast-rebuilt | 122-03_falling-market-persistent-selling | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | 7.a: 122-03.a1.a1_persistent-selling-rerun-properly; 7.g: 122-03.a1.g1_calm-falling-persistent-selling | 1.23 | 13.6 |
| 122-03.a1.g1_calm-falling-persistent-selling | 122-03.a1_persistent-selling-forecast-rebuilt | plan | not observable | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | 7.a: 122-03.a1.g1.a1_calm-falling-persistent-selling-all-coins; 7.g: no ideas: Over the 14 angles read in round 2 (7 measures in 2 falling regimes), plus quartiles, terciles, years, windows and coins, no pattern stood out from chance once cases are clustered by day; the only one past t 2 (F5) is already held on the map, and the tested idea itself was never traded because its forecast stayed at 0 (F1), so it should be re-run once its down-share component is repaired rather than replaced. | 1.21 | 12.3 |
| 122-03.a1.a1_persistent-selling-rerun-properly | 122-03.a1_persistent-selling-forecast-rebuilt | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | - | 0.46 | 12.2 |
| 122-01.c1_calm-falling-weakness-continues | 122-01_falling-market-weakness-continues | plan | no effect (-0.58) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-01.c1.c1_agitated-fall-deep-drop-rebound; 7.g: 122-01.c1.g1_aged-calm-decline-keeps-falling, 122-01.c1.g2_calm-decline-fresh-leg-continues | 1.37 | 12.9 |
| 123-01_weakness-without-climax-continues | - | plan | no effect (+0.47) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 123-01.c1_calm-bear-no-climax-falls, 123-01.c2_agitated-bear-deep-fall-rebound | 1.95 | 12.1 |
| 123-02_weakness-far-from-climax-continues | - | plan | inconclusive (+0.21) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 123-02.b1_calm-bear-weakness-continues, 123-02.b2_fresh-climax-extends-decline | 0.82 | 12.4 |
| 123-03_drawdown-without-climax-extends | - | missing-components | - | - | - | - | 0.15 | 0.6 |
| 123-02.b1_calm-bear-weakness-continues | 123-02_weakness-far-from-climax-continues | plan | no effect (+0.78) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 123-02.b1.c1_no-climax-weakness-continues | 0.71 | 11.6 |

## Consumption
11 ideas, 12.01 USD, 125.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.55 | 5.0 |
| step4_backtest | 0.00 | 98.4 |
| step5_verdict | 2.70 | 8.0 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 1.90 | 4.7 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.a | 1.13 | 2.5 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.b | 0.39 | 1.1 |
| step7_7.c | 2.34 | 5.2 |
