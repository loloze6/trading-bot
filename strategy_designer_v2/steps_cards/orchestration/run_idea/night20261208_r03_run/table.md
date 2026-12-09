# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-01_month-end-volume-lifts-start | - | plan | mismatch | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar, Trades per day) | - | - | 2.71 | 10.1 |
| 114-02_month-start-volume-lifts-price | - | plan | inconclusive (+1.27) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.b1_month-start-volume-more-coins, 114-02.b2_month-start-volume-three-day-lift; 7.g: 114-02.g1_rising-agitated-sharp-fall-rebound | 1.12 | 11.7 |
| 114-02.b1_month-start-volume-more-coins | 114-02_month-start-volume-lifts-price | plan | inconclusive (+1.52) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-02.b1.b1_heavy-month-end-volume-4-day-rise, 114-02.b1.b2_heavy-month-start-volume-5-day-hold | 0.74 | 10.6 |
| 114-02.b2_month-start-volume-three-day-lift | 114-02_month-start-volume-lifts-price | plan | inconclusive (+1.76) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.b2.b1_month-start-volume-lift-wider; 7.g: no ideas: Across the turn-of-month calendar, weekday, volume ratio, day-return × volume, volatility level, regime, regime × past return and year, no pattern stands out from chance beyond the many angles examined (F1 to F7), and the volume side of the brief points the wrong way (F2). | 1.22 | 11.5 |
| 114-02.b1.b1_heavy-month-end-volume-4-day-rise | 114-02.b1_month-start-volume-more-coins | plan | inconclusive (+1.20) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.b1.b1.b1_month-end-volume-more-coins; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.12 | 11.7 |
| 114-02.b2.b1_month-start-volume-lift-wider | 114-02.b2_month-start-volume-three-day-lift | plan | mismatch | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.g: no ideas: I looked at the turn-of-month days, volume against the same weekday, weekday, regime, past 1-day and 5-day moves, range, close position, the book's day-of-month returns and its trades. Nothing stands out from chance across that many angles: the turn-of-month drift has t 1.48, volume at the month's turn is lower rather than heavier, and the only strong pattern (a low close rebounding in a choppy agitated market) is already in the regime map. | 0.70 | 10.9 |
| 114-02.b1.b2_heavy-month-start-volume-5-day-hold | 114-02.b1_month-start-volume-more-coins | plan | mismatch | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.01 | 11.9 |
| 114-02.g1_rising-agitated-sharp-fall-rebound | 114-02_month-start-volume-lifts-price | plan | inconclusive (+1.07) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.g1.b1_sharp-fall-rebound-more-coins, 114-02.g1.b2_turn-of-month-sharp-fall-rebound; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.13 | 10.8 |
| 114-02.g1.b1_sharp-fall-rebound-more-coins | 114-02.g1_rising-agitated-sharp-fall-rebound | plan | inconclusive (+1.28) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 114-02.g1.b1.b1_sharp-fall-rebound-all-coins, 114-02.g1.b1.b2_sharp-fall-rebound-rising-market; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.07 | 10.9 |
| 114-02.g1.b2_turn-of-month-sharp-fall-rebound | 114-02.g1_rising-agitated-sharp-fall-rebound | plan | no effect (-0.43) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-02.g1.b2.c1_month-turn-fall-rebound-three-days; 7.g: 0 ideas, 3 discoveries (2 explorations) | 1.18 | 11.0 |
| 114-02.b1.b1.b1_month-end-volume-more-coins | 114-02.b1.b1_heavy-month-end-volume-4-day-rise | plan | inconclusive (+1.08) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. Days around the month's turn earn no more than other days (F3) and trade on lighter volume, not heavier (F4). The idea's volume grading shows no slope (F2) in any year or regime (F5). The test already used every coin and fold available, so more data cannot sharpen it. The one clear grading at month end (F6) is a momentum effect off the theme, not shown to belong to the month's turn.; 7.g: 114-02.b1.b1.b1.g1_agitated-sharp-fall-next-day-rebound | 1.11 | 11.5 |

## Consumption
11 ideas, 13.11 USD, 122.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.56 | 5.8 |
| step4_backtest | 0.00 | 90.8 |
| step5_verdict | 2.29 | 6.9 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 3.85 | 9.4 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.c | 0.45 | 1.2 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 2.95 | 7.7 |
