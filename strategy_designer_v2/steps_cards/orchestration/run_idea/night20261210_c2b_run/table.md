# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 105-02.b1_fresh-low-rebound-more-coins | 105-02_fresh-lowest-close-rebound | plan | no effect (+0.99) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 105-02.b1.c1_fresh-low-ten-day-rebound, 105-02.b1.c2_fresh-low-still-pinned; 7.g: no ideas: Across the low's recency, depth from the low, bounce size, recent returns, volatility, close location, range, volume, down-day runs, weekday and next-day returns in falling agitated markets (79 independent cases), no pattern beyond the tested idea's own weak lean (t at most -1.73) stands apart from chance. | 1.07 | 13.6 |
| 033-01.d2.b2_outsized-fall-three-day-rebound | 033-01.d2_falling-agitated-fall-rebound | plan | inconclusive (+1.11) | not profitable enough (failed: Calmar) | - | 7.b: 033-01.d2.b2.b1_outsized-fall-rebound-more-coins, 033-01.d2.b2.b2_outsized-fall-next-day-rebound; 7.g: no ideas: In falling agitated, long, on the explore half (130 grid cases, 43 on down days), none of the features I tested stands out from chance across about 30 tables. That covered the scaled fall, 1-, 5- and 20-day returns, close location, range, distance from recent highs and lows, run length, volume, volatility ratio, weekday, window, coin, entry forecast and trade duration; the only monotone gradings (F5, F6) are the tested idea's own forecast and its exit. | 1.21 | 13.4 |
| 037-02.d2.b2_wide-day-fall-rebound | 037-02.d2_falling-agitated-sweep-rebound | plan | no effect (+0.46) | not profitable enough (failed: Calmar) | - | 7.c: 037-02.d2.b2.c1_swing-scaled-fall-rebounds, 037-02.d2.b2.c2_large-fall-rebounds-two-days; 7.g: no ideas: The width effect the brief claims is not in the data (F3), and the one pattern that stands out over chance, a next-day rebound after the largest falls (F2, F4), is already held in falling agitated by 041-03 and 047-01.b1. Nothing else across the regime, fall size, width, close location, body, run length, 5- and 20-day returns, drawdown, volume, swing level, weekday, year, coin and the book's extreme days stands out beyond the many angles looked at (F1, F5, F6). | 1.09 | 13.7 |
| 077-02.b2_deep-close-ten-day-rebound | 077-02_falling-agitated-deep-close-rebound | plan | inconclusive (+1.25) | not profitable enough (failed: Calmar) | - | 7.b: 077-02.b2.b1_deep-close-rebound-all-coins; 7.g: 0 ideas, 1 discoveries (2 explorations) | 0.91 | 14.9 |
| 103-03.b2_stretch-age-ten-day-rebound | 103-03_aged-agitation-decline-rise | plan | no effect (+0.44) | not profitable enough (failed: Calmar) | - | 7.c: 103-03.b2.c1_young-stretch-age-rebound; 7.g: no ideas: Across about 35 angles (age, recent returns, close location, range, volume, volatility, distance to recent high and low, weekday, coin, year and window) in falling agitated bars of only 3 coins and 91 three-day cases, no pattern stands out beyond what that many looks produce by chance. The tested age effect itself is flat (F1), and the book's gain is the regime's drift (F3). | 1.07 | 14.1 |
| 032-01.g1_monthly-low-exhaustion-rebound | 032-01_monthly-low-break-cascade | plan | no effect (+0.41) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 032-01.g1.c1_monthly-low-ten-day-rebound, 032-01.g1.c2_repeated-monthly-lows-exhaustion; 7.g: no ideas: Across returns, depth below the 30-day low and high, range placement, width, volume, volatility, weekday, coin and year, nothing inside the falling agitated regime stands out from chance after this many comparisons. The one reading near |t| 2 repeats an already held rebound idea, and the regime's own drift is already held. | 1.04 | 14.3 |
| 035-01.g1_second-down-day-rebound | 035-01_falling-agitated-scaled-fall-rebound | plan | no effect (-0.21) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 035-01.g1.c1_second-down-day-two-day-rebound, 035-01.g1.c2_two-day-fall-rebound; 7.g: no ideas: Nothing graded and specific to falling agitated markets stood out beyond chance. The scaled-fall rebound (F2) appears equally in rising and choppy regimes and is the brief's original idea rather than a new pattern. The Friday effect (F5) is a single slice found among about 90 examined, on 30 days, and cannot be written as a graded idea. The size (+0.00 % unusual move per case against a 0.34 % trade cost) leaves nothing for a variant of the tested idea. | 1.05 | 14.4 |
| 122-01_young-deep-fall-rebound | - | plan | no effect (+0.73) | not profitable enough (failed: Calmar) | - | 7.c: 122-01.c1_deep-leg-rebounds-regardless, 122-01.c2_old-deep-leg-rebounds | 1.96 | 13.9 |
| 124-01_worst-day-share-rebound | - | plan | no effect (-1.15) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 124-01.c1_violent-session-size-rebound | 0.66 | 12.9 |
| 122-02_concentrated-fall-share-rebound | - | plan | confirmed (+4.63) | not profitable enough (failed: Calmar) | - | 7.d: 122-02.d1_concentrated-fall-of-real-size, 122-02.d2_burst-ending-a-long-leg | 1.12 | 13.6 |
| 124-02_two-worst-days-share-rebound | - | plan | no effect (-1.05) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 124-02.c1_two-day-burst-quick-rebound, 124-02.c2_one-day-crash-quick-rebound | 0.70 | 12.5 |
| 122-03_fall-speed-rebound | - | plan | no effect (+0.96) | not profitable enough (failed: Calmar) | - | 7.c: 122-03.c1_young-deep-leg-rebound, 122-03.c2_recent-high-depth-rebound | 0.78 | 12.9 |
| 124-03_few-sessions-fall-rebound | - | plan | no effect (-1.05) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 124-03.c1_fresh-burst-rebound, 124-03.c2_violent-session-next-day-bounce; 7.g: no ideas: The burst-concentration signal points the wrong way and no slope across the angles checked (prior-day features, volume, close position, weekday, year, coin, horizons from 1 to 10 days, trade duration, the book's extreme days) stands out from chance; what the book earned is the falling-agitated regime's own rise, which the map already holds in five long rebound strategies. | 1.24 | 13.5 |
| 122-02.d2_burst-ending-a-long-leg | 122-02_concentrated-fall-share-rebound | missing-components | - | - | - | - | 0.09 | 0.4 |
| 036-01.g1_falling-agitated-scaled-fall-rebound | 036-01_agitated-scaled-fall-three-day-rebound | plan | inconclusive (+1.40) | profitable enough | - | 7.b: 036-01.g1.b1_scaled-fall-rebound-more-coins; 7.e: 036-01.g1.e1_scaled-three-day-fall-rebound, 036-01.g1.e2_deep-month-fall-ten-day-rebound, 036-01.g1.e3_aged-agitated-decline-rebound; 7.g: no ideas: Across the scaled fall, the multi-day returns, the close location, the range, the distance to the 20-day high and low, the volume, the swing ratio, the weekday and the size of the position, nothing in the falling agitated long box was both graded and clearly beyond chance (F1–F3). The weekday swing (F5) is ungraded and does not survive the number of angles looked at, so no idea is supported. | 1.85 | 15.5 |
| 036-01.g1.e1_scaled-three-day-fall-rebound | 036-01.g1_falling-agitated-scaled-fall-rebound | plan | inconclusive (+1.09) | profitable enough | - | 7.b: 036-01.g1.e1.b1_scaled-fall-rebound-more-coins; 7.e: 036-01.g1.e1.e2_sharp-drop-shallow-decline-rebound | 1.08 | 13.7 |
| 036-01.g1.e2_deep-month-fall-ten-day-rebound | 036-01.g1_falling-agitated-scaled-fall-rebound | plan | no effect (-0.34) | not profitable enough (failed: Calmar) | - | 7.c: 036-01.g1.e2.c1_agitated-one-day-fall-rebound, 036-01.g1.e2.c2_ten-day-slide-ten-day-rebound | 1.81 | 12.5 |
| 036-01.g1.e3_aged-agitated-decline-rebound | 036-01.g1_falling-agitated-scaled-fall-rebound | plan | no effect (+0.13) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 036-01.g1.e3.c1_agitated-fall-next-day-rebound | 0.67 | 11.6 |
| 036-01.g1.e1.e2_sharp-drop-shallow-decline-rebound | 036-01.g1.e1_scaled-three-day-fall-rebound | missing-components | - | - | - | - | 0.11 | 0.6 |
| 122-02.d1_concentrated-fall-of-real-size | 122-02_concentrated-fall-share-rebound | plan | confirmed (+2.72) | profitable enough | - | - | 0.40 | 36.8 |

## Consumption
20 ideas, 19.91 USD, 268.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 4.46 | 8.9 |
| step4_backtest | 0.00 | 195.6 |
| step5_verdict | 3.48 | 11.0 |
| step6_check | 0.00 | 0.6 |
| chart_files | 0.00 | 0.3 |
| step7_7.e | 1.03 | 2.5 |
| step7_7.d | 0.77 | 1.9 |
| step7_7.b | 1.73 | 4.3 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.g | 3.62 | 8.0 |
| step7_7.c | 4.81 | 11.5 |
| similarity_check | 0.00 | 0.2 |
| common_record | 0.00 | 20.7 |
| portfolio_update | 0.00 | 3.3 |
