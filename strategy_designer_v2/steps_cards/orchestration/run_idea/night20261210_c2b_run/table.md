# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 122-01_young-deep-fall-rebound | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 122-02_concentrated-fall-share-rebound | - | missing-components | - | - | - | - | 0.07 | 0.3 |
| 122-03_fall-speed-rebound | - | missing-components | - | - | - | - | 0.07 | 0.2 |
| 105-02.b1_fresh-low-rebound-more-coins | 105-02_fresh-lowest-close-rebound | plan | no effect (+0.99) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 105-02.b1.c1_fresh-low-ten-day-rebound, 105-02.b1.c2_fresh-low-still-pinned; 7.g: no ideas: Across the low's recency, depth from the low, bounce size, recent returns, volatility, close location, range, volume, down-day runs, weekday and next-day returns in falling agitated markets (79 independent cases), no pattern beyond the tested idea's own weak lean (t at most -1.73) stands apart from chance. | 1.07 | 13.6 |
| 033-01.d2.b2_outsized-fall-three-day-rebound | 033-01.d2_falling-agitated-fall-rebound | plan | inconclusive (+1.11) | not profitable enough (failed: Calmar) | - | 7.b: 033-01.d2.b2.b1_outsized-fall-rebound-more-coins, 033-01.d2.b2.b2_outsized-fall-next-day-rebound; 7.g: no ideas: In falling agitated, long, on the explore half (130 grid cases, 43 on down days), none of the features I tested stands out from chance across about 30 tables. That covered the scaled fall, 1-, 5- and 20-day returns, close location, range, distance from recent highs and lows, run length, volume, volatility ratio, weekday, window, coin, entry forecast and trade duration; the only monotone gradings (F5, F6) are the tested idea's own forecast and its exit. | 1.21 | 13.4 |
| 037-02.d2.b2_wide-day-fall-rebound | 037-02.d2_falling-agitated-sweep-rebound | plan | no effect (+0.46) | not profitable enough (failed: Calmar) | - | 7.c: 037-02.d2.b2.c1_swing-scaled-fall-rebounds, 037-02.d2.b2.c2_large-fall-rebounds-two-days; 7.g: no ideas: The width effect the brief claims is not in the data (F3), and the one pattern that stands out over chance, a next-day rebound after the largest falls (F2, F4), is already held in falling agitated by 041-03 and 047-01.b1. Nothing else across the regime, fall size, width, close location, body, run length, 5- and 20-day returns, drawdown, volume, swing level, weekday, year, coin and the book's extreme days stands out beyond the many angles looked at (F1, F5, F6). | 1.09 | 13.7 |

## Consumption
6 ideas, 3.61 USD, 41.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.50 | 1.9 |
| step4_backtest | 0.00 | 32.0 |
| step5_verdict | 0.62 | 2.1 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.53 | 0.9 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.g | 1.20 | 2.8 |
| step7_7.c | 0.77 | 1.7 |
