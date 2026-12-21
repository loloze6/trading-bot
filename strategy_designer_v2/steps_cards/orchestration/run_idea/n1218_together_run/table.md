# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-03_lone-rise-continues | - | plan | no effect (-0.50) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_broad-rise-fades-in-chop, 133-03.c2_lone-rise-in-uptrend | 0.72 | 11.1 |
| 133-03.c2_lone-rise-in-uptrend | 133-03_lone-rise-continues | plan | no effect (+0.68) | not profitable enough (failed: Sharpe minus holding's Sharpe) | not judged: the run serves no need | - | 7.c: 133-03.c2.c1_broad-rise-reverts-in-chop; 7.g: no ideas: Over more than 60 groupings checked across breadth, direction, regime, agitation, volatility, weekday, relative strength and the book's extreme days, no pattern reached a day-clustered t of 2. The best were +1.65 and -1.78, which is about what chance gives across that many cuts, so no finding can support a new idea. | 1.18 | 12.2 |
| 133-03.c2.c1_broad-rise-reverts-in-chop | 133-03.c2_lone-rise-in-uptrend | missing-components | - | - | - | - | - | 0.09 | 0.3 |
| 133-01_broad-fall-coin-rebounds | - | plan | no effect (-0.48) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_calm-broad-falls-continue, 133-01.c2_calm-broad-week-falls-extend | 2.38 | 5.1 |
| 133-02_broad-rise-coin-pulls-back | - | plan | no effect (-0.07) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_calm-broad-fall-continues, 133-02.c2_choppy-broad-rise-pulls-back | 0.86 | 4.8 |
| 133-04_lone-fall-continues | - | plan | no effect (+0.96) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-04.c1_lone-fall-rebounds-falling, 133-04.c2_lone-fall-continues-choppy, 133-04.c3_broad-fall-continues; 7.g: no ideas: I read 12 coin×breadth×size cells, 18 regime×direction cells, the breadth, market and own-move gradients, volatility terciles, weekdays and the book by window and coin. No pattern stands out from chance: the best is a breadth gradient at t 1.95 and a falling-calm cell at t 2.05, both expected among this many reads on 996 cases. The brief's contrast between broad moves reverting and lone moves continuing is not in these bars, and the sign that does show runs against it. | 1.39 | 5.7 |
| 133-01.c1_calm-broad-falls-continue | 133-01_broad-fall-coin-rebounds | plan | no effect (+0.18) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1.c1_calm-broad-rises-revert, 133-01.c1.c2_agitated-lone-falls-continue; 7.g: no ideas: Across breadth, side, regime, size of the move, weekday, volatility and year, no pattern stands out from chance given the many angles read; the only cell with t above 2 (F4) is not graded and not stable across years, and the tested effect itself is about 0.4 % of a usual move (F1). | 1.14 | 6.5 |
| 133-02.c1_calm-broad-fall-continues | 133-02_broad-rise-coin-pulls-back | plan | no effect (+0.18) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1.c1_falling-calm-broad-fall-continues, 133-02.c1.c2_falling-calm-lone-fall-rebounds; 7.g: 133-02.c1.g1_choppy-broad-rise-gives-back | 1.14 | 6.5 |
| 133-02.c1.g1_choppy-broad-rise-gives-back | 133-02.c1_calm-broad-fall-continues | plan | no effect (-0.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1.g1.c1_choppy-near-total-rise-gives-back, 133-02.c1.g1.c2_choppy-broad-rally-laggards-fall-back; 7.g: no ideas: Across about 60 cells by regime, agitation, side, share, relative move, market move, year, coin and weekday, nothing stands out beyond what chance gives. The calm-market give-back (t -1.96 on 14 days) is the strongest cell, but it rests on one year and one coin, and the brief's broad-against-lone contrast is absent (F1, F4, F6). | 1.19 | 6.1 |
| 133-03.c1_broad-rise-fades-in-chop | 133-03_lone-rise-continues | plan | no effect (-0.04) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1.c1_near-unanimous-rise-fades-chop, 133-03.c1.c2_market-lift-size-fades-chop, 133-03.c1.c3_laggards-of-broad-rise-fall; 7.g: 133-03.c1.g1_calm-broad-fall-continues | 1.27 | 6.4 |

## Consumption
10 ideas, 11.37 USD, 64.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.75 | 6.2 |
| step4_backtest | 0.00 | 35.0 |
| step5_verdict | 1.88 | 6.1 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 2.68 | 6.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.b | 0.00 | 0.1 |
| step7_7.c | 4.06 | 10.4 |
