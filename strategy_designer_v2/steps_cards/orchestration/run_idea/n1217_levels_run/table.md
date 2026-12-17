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

## Consumption
8 ideas, 7.30 USD, 118.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.93 | 4.7 |
| step4_backtest | 0.00 | 94.8 |
| step5_verdict | 1.93 | 7.8 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.84 | 2.2 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 1.04 | 2.7 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 2.57 | 6.0 |
