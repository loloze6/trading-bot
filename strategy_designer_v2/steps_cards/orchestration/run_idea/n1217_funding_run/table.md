# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-03_sustained-high-funding-lags-market | - | untestable | - | - | - | - | - | 0.10 | 0.5 |
| 133-04_sustained-low-funding-beats-market | - | untestable | - | - | - | - | - | 0.08 | 0.3 |
| 133-05_dip-under-high-funding-cascades | - | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | - | 0.60 | 16.0 |
| 133-07_high-funding-demand-persists | - | missing-components | - | - | - | - | - | 0.09 | 0.4 |
| 133-06_rise-under-low-funding-squeezes | - | plan | no effect (-1.65) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-06.c1_deep-low-funding-rebounds, 133-06.c2_squeeze-rise-in-falling-markets, 133-06.c3_high-funding-rally-persists; 7.g: no ideas: Over about 60 groupings and slopes, funding's gap from its own past shows no graded effect in any regime or horizon (F1, F2, F5). The only borderline pattern, low recent swing preceding better 3-day moves (F4), has a strongest t of 2.65 in one of many cells and a weak overall slope, so it does not stand out from chance. It also sits in choppy/calm territory already held by the regime map. | 2.72 | 14.9 |
| 133-06.c1_deep-low-funding-rebounds | 133-06_rise-under-low-funding-squeezes | plan | no effect (-0.07) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-06.c1.c1_choppy-crowded-longs-unwind, 133-06.c1.c2_calm-choppy-funding-fade; 7.g: 0 ideas, 2 discoveries (3 explorations) | 2.56 | 15.4 |
| 133-01_high-funding-gap-then-falls | - | plan | no effect (-1.35) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_high-funding-gap-slow-unwind, 133-01.c2_funding-gap-short-term-continuation | 3.25 | 14.0 |
| 133-02_low-funding-gap-then-rises | - | plan | no effect (-0.35) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_funding-gap-follows-crowd, 133-02.c2_low-funding-keeps-falling | 0.72 | 13.1 |

## Consumption
8 ideas, 10.12 USD, 74.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 6.15 | 5.5 |
| step4_backtest | 0.00 | 58.4 |
| step5_verdict | 1.18 | 3.8 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.09 | 2.2 |
| step7_7.c | 1.69 | 4.2 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
