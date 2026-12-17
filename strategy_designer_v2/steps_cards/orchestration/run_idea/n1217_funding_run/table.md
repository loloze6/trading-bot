# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-03_sustained-high-funding-lags-market | - | untestable | - | - | - | - | - | 0.10 | 0.5 |
| 133-04_sustained-low-funding-beats-market | - | untestable | - | - | - | - | - | 0.08 | 0.3 |
| 133-05_dip-under-high-funding-cascades | - | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | - | 0.60 | 16.0 |
| 133-06_rise-under-low-funding-squeezes | - | plan | no effect (-1.65) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-06.c1_deep-low-funding-rebounds, 133-06.c2_squeeze-rise-in-falling-markets, 133-06.c3_high-funding-rally-persists; 7.g: no ideas: Over about 60 groupings and slopes, funding's gap from its own past shows no graded effect in any regime or horizon (F1, F2, F5). The only borderline pattern, low recent swing preceding better 3-day moves (F4), has a strongest t of 2.65 in one of many cells and a weak overall slope, so it does not stand out from chance. It also sits in choppy/calm territory already held by the regime map. | 2.72 | 14.9 |
| 133-06.c1_deep-low-funding-rebounds | 133-06_rise-under-low-funding-squeezes | plan | no effect (-0.07) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-06.c1.c1_choppy-crowded-longs-unwind, 133-06.c1.c2_calm-choppy-funding-fade; 7.g: 0 ideas, 2 discoveries (3 explorations) | 2.56 | 15.4 |
| 133-01_high-funding-gap-then-falls | - | plan | no effect (-1.35) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_high-funding-gap-slow-unwind, 133-01.c2_funding-gap-short-term-continuation | 3.25 | 14.0 |
| 133-02_low-funding-gap-then-rises | - | plan | no effect (-0.35) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_funding-gap-follows-crowd, 133-02.c2_low-funding-keeps-falling | 0.72 | 13.1 |
| 133-07_high-funding-demand-persists | - | plan | inconclusive (+1.33) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-07.b1_funding-above-average-persists-wider; 7.g: no ideas: No pattern stands out from chance once the cases of one day are taken together and the many angles looked at are counted. The only strong readings (F2, F3) come from 8 days of one window in falling agitated. The other leads (F4, F5) lose their strength when clustered by day and do not hold window by window. | 1.25 | 14.7 |
| 134-01_low-recent-swing-then-rises | - | plan | no effect (+0.06) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: no ideas: The theme's effect is not in the data. A coin's recent swing level within its own past year predicts neither a drift above normal when quiet nor a lag when agitated, at any horizon from 1 to 21 days (F1, F3). The ordering is not graded (F2), and neither the opposite effect nor the swing-shrinkage variant appears (F4, F5). The only signs are unstable across years and coins (F6). | 0.68 | 10.9 |
| 133-06.c2_squeeze-rise-in-falling-markets | 133-06_rise-under-low-funding-squeezes | plan | no effect (+0.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-06.c2.c1_crowded-rise-keeps-rising, 133-06.c2.c2_rising-market-funding-continuation | 0.67 | 13.2 |

## Consumption
10 ideas, 12.62 USD, 113.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 6.45 | 6.8 |
| step4_backtest | 0.00 | 89.5 |
| step5_verdict | 1.76 | 5.7 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 1.48 | 3.2 |
| step7_7.c | 2.43 | 6.2 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 0.50 | 0.9 |
| step7_7.d | 0.00 | 0.1 |
