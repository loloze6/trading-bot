# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-03_lone-rise-continues | - | plan | no effect (-0.50) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_broad-rise-fades-in-chop, 133-03.c2_lone-rise-in-uptrend | 0.72 | 11.1 |
| 133-03.c1_broad-rise-fades-in-chop | 133-03_lone-rise-continues | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-03.c2_lone-rise-in-uptrend | 133-03_lone-rise-continues | plan | no effect (+0.68) | not profitable enough (failed: Sharpe minus holding's Sharpe) | not judged: the run serves no need | - | 7.c: 133-03.c2.c1_broad-rise-reverts-in-chop; 7.g: no ideas: Over more than 60 groupings checked across breadth, direction, regime, agitation, volatility, weekday, relative strength and the book's extreme days, no pattern reached a day-clustered t of 2. The best were +1.65 and -1.78, which is about what chance gives across that many cuts, so no finding can support a new idea. | 1.18 | 12.2 |
| 133-03.c2.c1_broad-rise-reverts-in-chop | 133-03.c2_lone-rise-in-uptrend | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-01_broad-fall-coin-rebounds | - | plan | no effect (-0.48) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_calm-broad-falls-continue, 133-01.c2_calm-broad-week-falls-extend | 2.38 | 5.1 |
| 133-02_broad-rise-coin-pulls-back | - | plan | no effect (-0.07) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_calm-broad-fall-continues, 133-02.c2_choppy-broad-rise-pulls-back | 0.86 | 4.8 |
| 133-04_lone-fall-continues | - | plan | no effect (+0.96) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-04.c1_lone-fall-rebounds-falling, 133-04.c2_lone-fall-continues-choppy, 133-04.c3_broad-fall-continues; 7.g: no ideas: I read 12 coin×breadth×size cells, 18 regime×direction cells, the breadth, market and own-move gradients, volatility terciles, weekdays and the book by window and coin. No pattern stands out from chance: the best is a breadth gradient at t 1.95 and a falling-calm cell at t 2.05, both expected among this many reads on 996 cases. The brief's contrast between broad moves reverting and lone moves continuing is not in these bars, and the sign that does show runs against it. | 1.39 | 5.7 |

## Consumption
7 ideas, 6.71 USD, 39.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.33 | 4.4 |
| step4_backtest | 0.00 | 23.7 |
| step5_verdict | 1.06 | 3.4 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.99 | 1.9 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.c | 2.33 | 5.6 |
