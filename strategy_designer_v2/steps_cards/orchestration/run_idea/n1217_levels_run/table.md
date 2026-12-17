# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_much-tested-low-gives-way | - | plan | inconclusive (+1.19) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1_tested-low-breaks-when-falling, 133-01.b2_tested-low-more-coins | 0.91 | 15.0 |
| 133-02_much-tested-high-gives-way | - | plan | no effect (-0.54) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_much-tested-low-gives-way-falling | 0.95 | 15.7 |
| 133-03_broken-tested-low-runs-down | - | plan | inconclusive (+1.96) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b1_broken-tested-low-more-coins, 133-03.b2_calm-broken-low-runs-down | 0.74 | 14.6 |
| 133-04_broken-tested-high-runs-up | - | plan | no effect (+0.78) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.c: 133-04.c1_broken-tested-low-keeps-falling, 133-04.c2_fresh-high-break-runs-up; 7.g: 133-04.g1_calm-downtrend-low-break-continues | 1.27 | 16.2 |
| 133-01.b1_tested-low-breaks-when-falling | 133-01_much-tested-low-gives-way | plan | inconclusive (+1.05) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.b1.b1_fast-drop-through-tested-low, 133-01.b1.b2_tested-low-more-coins | 0.76 | 14.2 |
| 133-03.b1_broken-tested-low-more-coins | 133-03_broken-tested-low-runs-down | plan | inconclusive (+1.82) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b1.b1_broken-tested-low-more-coins, 133-03.b1.b2_broken-tested-low-ten-days, 133-03.b1.b3_calm-broken-tested-low | 0.57 | 13.5 |
| 133-01.b2_tested-low-more-coins | 133-01_much-tested-low-gives-way | plan | inconclusive (+2.33) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: no ideas: The test already used every coin and fold available, and the effect cannot be located: the fall is not graded by the number of tests (F2), fades within 10 days instead of running on (F3), and shows only in a few coins, years or unsettled-agitation days that no idea can name (F4); so the theme's effect is not in the data. | 0.97 | 15.3 |
| 133-03.b2_calm-broken-low-runs-down | 133-03_broken-tested-low-runs-down | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b2.b1_calm-broken-low-more-coins, 133-03.b2.b2_calm-broken-low-twenty-days; 7.g: no ideas: The one pattern that stands out (F1, F2: in calm markets, closes low in the 90-day range keep falling, graded by range position) repeats strategies the regime map already holds. These are 035-01.b1 "calm market nearness to high", which bets both sides, and the falling calm short fades (070-01.b1.b1 "calm decline depth fade", 070-01.b1.b1.b1). The tested idea's test-count grading itself shows no separate effect (F5). Every other angle I looked at (trend × agitation cells, forecast bins, 20-day and 5-day returns, volatility level and volatility ratio, distance to the 90-day low, day range, close location, weekday, book returns by regime and by coin) gave nothing stable across window halves (F6). | 1.15 | 14.4 |
| 133-01.b1.b1_fast-drop-through-tested-low | 133-01.b1_tested-low-breaks-when-falling | plan | no effect (+0.87) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.b1.b1.c1_tested-low-in-calm-decline, 133-01.b1.b1.c2_sharp-drop-longer-follow-through; 7.g: no ideas: Across touches near lows and highs, breaks of tested levels, regimes by 5-day-move quintile, weekdays, trades by forecast size and the book's tails, nothing stands out beyond chance. The one strong pattern, weakness in falling calm markets, is an ungraded regime drift that the map already holds with 8 falling-calm short strategies, and the brief's wear-out grading appears only in buckets of 1 to 5 cases. | 1.47 | 16.9 |
| 133-03.b2.b1_calm-broken-low-more-coins | 133-03.b2_calm-broken-low-runs-down | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b2.b1.b1_calm-broken-low-all-coins; 7.g: no ideas: The one pattern that stands out (F5) is the calm-market distance-to-high fade the map already holds (035-01.b1, 070-01.b1.b1). The on-theme patterns are either not graded (F2, F3, F6), as an idea must be, or not distinguishable from chance across the roughly 60 groupings looked at: forecast terciles, trend by agitation, distance to the 90-day low and high, last-day move, 20-day return, weekday, and touch counts of low and high breaks by agitation (F6, F7). | 1.01 | 14.3 |
| 133-01.b1.b2_tested-low-more-coins | 133-01.b1_tested-low-breaks-when-falling | plan | no effect (+0.56) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.b1.b2.c1_retested-low-falls-three-days, 133-01.b1.b2.c2_calm-bear-retest-falls; 7.g: 133-01.b1.b2.g1_broken-shelf-of-lows-continues, 133-01.b1.b2.g2_break-of-worn-support-continues | 1.23 | 16.0 |
| 133-03.b1.b2_broken-tested-low-ten-days | 133-03.b1_broken-tested-low-more-coins | plan | inconclusive (+2.23) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-03.b1.b2.b1_broken-low-after-rebound; 7.g: 133-03.b1.b2.g1_calm-broken-low-continuation | 1.18 | 15.6 |

## Consumption
12 ideas, 12.19 USD, 181.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.43 | 7.5 |
| step4_backtest | 0.00 | 142.3 |
| step5_verdict | 2.79 | 10.8 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 2.61 | 6.9 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 2.14 | 5.5 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 3.22 | 7.8 |
