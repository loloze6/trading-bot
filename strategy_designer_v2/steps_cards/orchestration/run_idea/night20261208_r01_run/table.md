# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 114-01_young-fall-keeps-falling | - | plan | no effect (-0.61) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-01.c1_young-decline-bounces-given-back, 114-01.c2_young-declines-rebound | 0.86 | 10.5 |
| 114-03_sharp-break-young-rebound | - | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.g: 114-03.g1_aged-downtrend-keeps-sliding, 114-03.g2_young-decline-bounce-continues | 0.89 | 11.7 |
| 115-01_choppy-deep-below-high-slides | - | plan | no effect (+0.48) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 115-01.c1_choppy-raw-depth-slides; 7.g: 115-01.g1_swing-scaled-choppy-depth-slide, 115-01.g2_calm-chop-depth-slide | 1.47 | 14.9 |
| 114-03.g1_aged-downtrend-keeps-sliding | 114-03_sharp-break-young-rebound | plan | inconclusive (-0.95) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-03.g1.b1_aged-downtrend-more-coins, 114-03.g1.b2_aged-calm-downtrend-slides; 7.g: 114-03.g1.g1_choppy-slide-twenty-day-continuation, 114-03.g1.g2_lost-uptrend-slide-continues | 1.25 | 11.3 |
| 114-03.g1.b1_aged-downtrend-more-coins | 114-03.g1_aged-downtrend-keeps-sliding | plan | inconclusive (+1.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. The tested idea is short of the bar with no more data available (F1, F6), and its effect neither grows with the fall's age nor holds in any coin, year, regime or horizon (F2–F5); the only clear effect is in the choppy regime, off this brief's falling-market situation (F8).; 7.g: 0 ideas, 2 discoveries (2 explorations) | 0.93 | 12.0 |
| 114-03.g1.b2_aged-calm-downtrend-slides | 114-03.g1_aged-downtrend-keeps-sliding | plan | no effect (+0.50) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-03.g1.b2.c1_aged-calm-decline-slides-further, 114-03.g1.b2.c2_aged-agitated-decline-rebounds, 114-03.g1.b2.c3_calm-decline-short-term-continuation; 7.g: 114-03.g1.b2.g1_choppy-slide-keeps-sliding | 1.08 | 13.6 |
| 114-03.g2_young-decline-bounce-continues | 114-03_sharp-break-young-rebound | plan | inconclusive (+1.27) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-03.g2.b1_young-decline-bounce-more-coins, 114-03.g2.b2_young-decline-bounce-five-days; 7.g: no ideas: Neither the falling state's age nor the 10-day rise grades the next 10 days in this data (F1–F4); the one regime contrast repeats long strategies already held in falling agitated markets (F5); and the other patterns are not stronger than chance across about 60 cells of offsets, ages, quintiles, weekdays and regimes (F6). | 1.19 | 13.9 |
| 114-03.g2.b1_young-decline-bounce-more-coins | 114-03.g2_young-decline-bounce-continues | plan | inconclusive (+1.81) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-03.g2.b1.b1_young-decline-bounce-full-coin-set; 7.g: 114-03.g2.b1.g1_choppy-slide-keeps-falling | 1.06 | 12.7 |
| 114-02_young-fall-bounce-given-back | - | plan | no effect (-0.11) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-02.c1_young-decline-rebounds, 114-02.c2_aged-decline-keeps-sliding; 7.g: 114-02.g1_quiet-pause-in-decline-resumes | 2.37 | 12.6 |
| 114-03.g2.b2_young-decline-bounce-five-days | 114-03.g2_young-decline-bounce-continues | plan | no effect (-0.57) | not profitable enough (failed: Calmar) | - | 7.c: 114-03.g2.b2.c1_young-decline-bounce-ten-days, 114-03.g2.b2.c2_agitated-young-fall-bounce, 114-03.g2.b2.c3_aged-decline-keeps-sliding; 7.g: no ideas: Across all the angles looked at (forecast ingredients, falling-state age, regime and agitation cells, past-rise quintiles, range position, scaled 1-day moves, volatility, weekday, positions, windows, years, coins), no pattern stands out beyond multiple-testing chance. The one graded reading near t 2.5 (F3) rests on 21 to 42 days and repeats a falling-agitated idea the map already holds, and the choppy underperformance (F4) is an ungraded condition carried by one year. | 1.19 | 12.1 |
| 114-02.g1_quiet-pause-in-decline-resumes | 114-02_young-fall-bounce-given-back | plan | no effect (-2.07) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-02.g1.c1_quiet-pause-rebounds-calm-decline, 114-02.g1.c2_aging-decline-keeps-sliding; 7.g: 114-02.g1.g1_wide-week-in-calm-decline, 114-02.g1.g2_wide-down-week-continues | 1.31 | 14.6 |
| 114-03.g2.b1.b1_young-decline-bounce-full-coin-set | 114-03.g2.b1_young-decline-bounce-more-coins | plan | no effect (+0.85) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 114-03.g2.b1.b1.c1_agitated-young-decline-bounce-persists, 114-03.g2.b1.b1.c2_young-declines-rebound-old-slide; 7.g: 114-03.g2.b1.b1.g1_choppy-slide-keeps-falling | 1.14 | 11.9 |
| 114-02.g1.g1_wide-week-in-calm-decline | 114-02.g1_quiet-pause-in-decline-resumes | plan | confirmed (-3.16) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.g: no ideas: The idea's width effect depends on the grid's phase (F1) and is far too small to pay (F2), and the brief's young-decline effect is absent (F3). The one robust pattern, the Saturday rise (F5), is a fixed calendar effect: I found no grading of it, and it sits next to the already-held late-week gain idea (045-01), so it supports no graded idea of its own. | 0.76 | 13.9 |
| 114-03.g1.g1_choppy-slide-twenty-day-continuation | 114-03.g1_aged-downtrend-keeps-sliding | plan | inconclusive (+1.60) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 114-03.g1.g1.b1_choppy-slide-on-more-coins; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.27 | 14.5 |

## Consumption
14 ideas, 16.79 USD, 180.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.01 | 9.6 |
| step4_backtest | 0.00 | 132.0 |
| step5_verdict | 2.74 | 9.0 |
| step6_check | 0.00 | 0.6 |
| chart_files | 0.00 | 0.3 |
| step7_7.g | 5.72 | 14.1 |
| step7_7.e | 0.00 | 0.2 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.d | 0.00 | 0.2 |
| step7_7.b | 1.92 | 5.3 |
| step7_7.c | 3.40 | 8.5 |
| similarity_check | 0.00 | 0.2 |
