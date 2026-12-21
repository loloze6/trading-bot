# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_large-trade-move-continues | - | plan | no effect (-1.27) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_crowd-selloff-rebounds-two-days, 133-01.c2_choppy-crowd-selloff-rebounds, 133-01.c3_crowd-rally-continues-next-day | 0.89 | 12.9 |
| 133-01.c1_crowd-selloff-rebounds-two-days | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-01.c2_choppy-crowd-selloff-rebounds | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-01.c3_crowd-rally-continues-next-day | 133-01_large-trade-move-continues | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-02_sustained-large-trades-extend-move | - | plan | no effect (-0.44) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_crowd-driven-rises-keep-going, 133-02.c2_large-trade-moves-partly-reverse; 7.g: 133-02.g1_small-trade-moves-keep-going, 133-02.g2_crowd-burst-move-continues | 2.70 | 15.2 |
| 133-02.g1_small-trade-moves-keep-going | 133-02_sustained-large-trades-extend-move | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-02.g2_crowd-burst-move-continues | 133-02_sustained-large-trades-extend-move | plan | confirmed (+2.08) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.d: 133-02.g2.d1_crowd-up-burst-keeps-rising, 133-02.g2.d2_crowd-up-burst-in-uptrend; 7.g: 133-02.g2.g1_rising-crowd-burst-rise-continues, 133-02.g2.g2_small-trade-rise-continues | 1.39 | 15.0 |
| 133-02.g2.d1_crowd-up-burst-keeps-rising | 133-02.g2_crowd-burst-move-continues | plan | confirmed (+2.89) | profitable enough | not judged: the run serves no need | - | - | 0.30 | 37.2 |
| 133-02.g2.d2_crowd-up-burst-in-uptrend | 133-02.g2_crowd-burst-move-continues | plan | confirmed (+2.49) | profitable enough | not judged: the run serves no need | - | 7.g: 133-02.g2.d2.g1_quiet-small-trade-rise-fades, 133-02.g2.d2.g2_agitated-sharp-fall-next-day-rebound | 0.96 | 39.8 |
| 133-02.g2.g1_rising-crowd-burst-rise-continues | 133-02.g2_crowd-burst-move-continues | plan | confirmed (+2.49) | profitable enough | not judged: the run serves no need | - | 7.g: no ideas: The backtest record passed to this step was empty (0 coins, 0 windows, no columns), so no pattern could be measured on any angle. No idea can rest on a finding. The exploration should be rerun once the record's bars, days and trades are loaded. | 0.88 | 36.3 |
| 133-02.g2.g2_small-trade-rise-continues | 133-02.g2_crowd-burst-move-continues | plan | no effect (+0.31) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.c: 133-02.g2.g2.c1_trade-count-burst-moves-continue, 133-02.g2.g2.c2_trade-burst-continuation-rising, 133-02.g2.g2.c3_small-trade-moves-keep-going, 133-02.g2.g2.c4_small-trade-rise-in-uptrends; 7.g: 133-02.g2.g2.g1_trade-count-burst-move-continues, 133-02.g2.g2.g2_crowd-rise-keeps-rising | 2.56 | 12.6 |
| 133-02.g2.g2.g1_trade-count-burst-move-continues | 133-02.g2.g2_small-trade-rise-continues | missing-components | - | - | - | - | - | 0.08 | 0.3 |
| 133-02.g2.g2.g2_crowd-rise-keeps-rising | 133-02.g2.g2_small-trade-rise-continues | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-02.g2.d2.g1_quiet-small-trade-rise-fades | 133-02.g2.d2_crowd-up-burst-in-uptrend | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.g: 133-02.g2.d2.g1.g1_crowd-burst-move-continues, 133-02.g2.d2.g1.g2_trade-count-surge-continuation | 0.78 | 11.9 |
| 133-03_small-trade-burst-move-reverts | - | plan | inconclusive (+1.55) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b1_small-trade-burst-reverts-more-coins, 133-03.b2_small-trade-sell-off-rebounds; 7.g: 133-03.g1_crowd-selloff-burst-rebounds, 133-03.g2_uptrend-crowd-selloff-rebound | 2.79 | 14.1 |
| 133-03.b1_small-trade-burst-reverts-more-coins | 133-03_small-trade-burst-move-reverts | plan | no effect (+0.99) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.b1.c1_small-trade-selloff-rebounds, 133-03.b1.c2_uptrend-small-trade-dip-rebounds | 0.81 | 11.4 |
| 133-03.b2_small-trade-sell-off-rebounds | 133-03_small-trade-burst-move-reverts | plan | inconclusive (+3.16) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b2.b1_agitated-crowd-sell-off-rebounds; 7.g: 133-03.b2.g1_trade-count-burst-fall-rebound | 1.07 | 12.8 |
| 133-03.b2.b1_agitated-crowd-sell-off-rebounds | 133-03.b2_small-trade-sell-off-rebounds | plan | inconclusive (+1.70) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b2.b1.b1_crowd-sell-off-more-coins; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.05 | 12.3 |
| 133-03.g1_crowd-selloff-burst-rebounds | 133-03_small-trade-burst-move-reverts | plan | inconclusive (+3.16) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.g1.b1_crowd-selloff-rebounds-agitated; 7.g: 133-03.g1.g1_agitated-crowd-selloff-rebound | 1.07 | 12.7 |
| 133-03.g1.b1_crowd-selloff-rebounds-agitated | 133-03.g1_crowd-selloff-burst-rebounds | plan | inconclusive (+2.33) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.b: 133-03.g1.b1.b1_crowd-selloff-rebound-more-coins; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.93 | 16.8 |

## Consumption
20 ideas, 19.70 USD, 263.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 6.03 | 10.1 |
| step4_backtest | 0.00 | 137.2 |
| step5_verdict | 2.88 | 9.8 |
| step6_check | 0.00 | 0.7 |
| chart_files | 0.00 | 0.3 |
| step7_7.g | 5.09 | 13.1 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.e | 0.00 | 0.2 |
| step7_7.d | 0.56 | 1.2 |
| step7_7.b | 3.01 | 9.6 |
| step7_7.c | 2.12 | 4.8 |
| similarity_check | 0.00 | 0.5 |
| common_record | 0.00 | 64.1 |
| portfolio_update | 0.00 | 11.2 |
