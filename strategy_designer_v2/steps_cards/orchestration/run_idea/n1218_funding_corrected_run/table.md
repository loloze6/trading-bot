# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_high-funding-precedes-decline | - | missing-components | - | - | - | - | - | 0.12 | 0.6 |
| 133-02_low-funding-precedes-rise | - | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-03_sustained-long-carry-precedes-decline | - | plan | no effect (-0.66) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_calm-long-carry-persists, 133-03.c2_long-carry-persists-ten-days, 133-03.c3_paid-shorts-cover-upward | 0.72 | 13.8 |
| 133-04_sustained-short-carry-precedes-rise | - | plan | no effect (-0.23) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-04.c1_funding-excess-persists-five-days, 133-04.c2_calm-market-funding-excess-continues | 0.75 | 12.9 |
| 133-05_negative-funding-precedes-rise | - | plan | no effect (+0.58) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-05.c1_high-funding-persists-falling, 133-05.c2_funding-below-usual-precedes-rise; 7.g: 133-05.g1_funding-below-own-norm-rises, 133-05.g2_extreme-funding-either-way-rises, 133-05.g3_outsized-day-then-rise | 1.10 | 15.3 |
| 133-05.g1_funding-below-own-norm-rises | 133-05_negative-funding-precedes-rise | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-05.g2_extreme-funding-either-way-rises | 133-05_negative-funding-precedes-rise | missing-components | - | - | - | - | - | 0.07 | 0.2 |
| 133-05.g3_outsized-day-then-rise | 133-05_negative-funding-precedes-rise | plan | confirmed (+3.26) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.d: 133-05.g3.d1_outsized-rise-then-rise, 133-05.g3.d2_agitated-outsized-rise-continues, 133-05.g3.d3_outsized-rise-in-uptrend; 7.g: 0 ideas, 1 discoveries (3 explorations) | 1.42 | 18.4 |
| 133-05.g3.d1_outsized-rise-then-rise | 133-05.g3_outsized-day-then-rise | plan | no effect (-0.36) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-05.g3.d1.c1_outsized-fall-rebounds-next-day, 133-05.g3.d1.c2_outsized-day-reverses-two-days, 133-05.g3.d1.c3_choppy-outsized-day-reverses; 7.g: 0 ideas, 1 discoveries (3 explorations) | 1.27 | 17.5 |
| 133-05.g3.d2_agitated-outsized-rise-continues | 133-05.g3_outsized-day-then-rise | plan | no verdict | not checked | not judged: the run serves no need | - | - | 0.09 | 9.5 |
| 133-05.g3.d3_outsized-rise-in-uptrend | 133-05.g3_outsized-day-then-rise | plan | inconclusive (+1.95) | profitable enough | not judged: the run serves no need | - | 7.b: 133-05.g3.d3.b1_outsized-rise-uptrend-more-coins; 7.e: 0 ideas, 2 discoveries (2 explorations); 7.g: 0 ideas, 1 discoveries (2 explorations) | 3.03 | 18.7 |
| 133-05.g3.d3.b1_outsized-rise-uptrend-more-coins | 133-05.g3.d3_outsized-rise-in-uptrend | plan | inconclusive (+1.82) | profitable enough | not judged: the run serves no need | - | 7.b: 133-05.g3.d3.b1.b1_outsized-rise-uptrend-agitated; 7.e: 0 ideas, 3 discoveries (2 explorations); 7.g: no ideas: Across the regimes, the scaled up day, the 20-day return, volume, weekday and window angles, the patterns that came out are either within chance given the number of looks (rising calm t 2.21), unstable between the halves (falling calm t 3.06 against 0.07), or already held on the regime map (rising-calm momentum, falling-calm decline fade, late-week gain). | 1.68 | 18.6 |

## Consumption
12 ideas, 10.44 USD, 126.4 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.50 | 5.2 |
| step4_backtest | 0.00 | 99.5 |
| step5_verdict | 1.34 | 4.3 |
| step6_check | 0.00 | 0.5 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 2.47 | 6.4 |
| step7_7.e | 1.22 | 2.8 |
| step7_7.b | 0.79 | 1.8 |
| step7_7.d | 0.54 | 1.2 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.c | 1.58 | 4.2 |
| similarity_check | 0.00 | 0.2 |
