# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 091-01_up-run-length-reverses-falling | - | plan | no effect (+1.25) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-01.c1_long-up-runs-keep-rising | 0.71 | 17.5 |
| 091-02_up-run-gain-given-back | - | plan | no effect (-0.69) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-02.c1_up-run-gain-fades-in-a-day | 0.70 | 16.9 |
| 091-01.c1_long-up-runs-keep-rising | 091-01_up-run-length-reverses-falling | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | 7.g: 091-01.c1.g1_brief-relief-run-fades | 0.78 | 17.6 |
| 091-02.c1_up-run-gain-fades-in-a-day | 091-02_up-run-gain-given-back | plan | no effect (+0.36) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: The theme's fade after up runs in falling coins shows only in the largest runs of the earlier windows (2018-2019, F3, F4). It reverses over the full sample to a small rise against the short (+0.16 %, strength 0.023, F2). It sits in no profile, run length or horizon that a short-only trader could act on (F5, F6), so the theme's effect is not in the data.; 7.g: no ideas: The only patterns that stand out are already held by the map (F2, F3, F4 and F5 repeat the falling-calm and falling-agitated cells), the theme's graded run effect is absent (F1), and the one robust new pattern is an ungraded time-of-day effect too small to cover a trade (F6). So none supports a new graded idea, on the theme or off it. | 1.13 | 18.9 |
| 091-01.c1.g1_brief-relief-run-fades | 091-01.c1_long-up-runs-keep-rising | plan | no effect (+0.87) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-01.c1.g1.c1_small-relief-rise-fades, 091-01.c1.g1.c2_brief-relief-fades-altcoins; 7.g: 0 ideas, 1 discoveries (3 explorations) | 1.43 | 26.1 |
| 092-01_long-up-run-pause-continues | - | plan | no effect (-0.47) | profitable enough | - | 7.c: 092-01.c1_falling-market-long-run-pause-continues, 092-01.c2_short-relief-bounce-resumes-falling, 092-01.c3_shallow-up-run-fades-next-day; 7.e: 092-01.e1_calm-uptrend-run-pause-continues; 7.g: 092-01.g1_falling-market-long-run-continuation | 1.64 | 19.7 |
| 092-01.e1_calm-uptrend-run-pause-continues | 092-01_long-up-run-pause-continues | plan | no effect (+0.98) | profitable enough | - | 7.c: 092-01.e1.c1_long-run-pause-continues; 7.e: 092-01.e1.e1_calm-run-pause-ten-days, 092-01.e1.e2_shallow-pause-after-climb; 7.g: no ideas: The only long-run continuation (runs of 6-8 bars in rising calm, F1) rests on 2020 alone and on few cases split across coins with no common sign (F2). The run's gain does not grade the move (F3). The falling-market short-run fade (F4) changes sign between years and coins and is already held in the map's falling calm short cell. Hour, weekday, volatility level and the prior day's move show nothing beyond chance across the angles examined (F5). | 1.54 | 26.9 |
| 092-01.e1.e1_calm-run-pause-ten-days | 092-01.e1_calm-uptrend-run-pause-continues | plan | no effect (+0.64) | profitable enough | - | 7.c: 092-01.e1.e1.c1_calm-run-pause-five-days, 092-01.e1.e1.c2_calm-run-pause-three-days; 7.e: 092-01.e1.e1.e1_long-run-pause-continues, 092-01.e1.e1.e2_calm-long-run-pause-continuation | 1.21 | 25.3 |
| 092-01.e1.e2_shallow-pause-after-climb | 092-01.e1_calm-uptrend-run-pause-continues | plan | inconclusive (+1.06) | profitable enough | - | 7.b: 092-01.e1.e2.b1_long-climb-pause-continues, 092-01.e1.e2.b2_run-length-predicts-continuation; 7.e: 092-01.e1.e2.e1_up-bar-count-continuation | 1.22 | 25.2 |
| 091-03_one-sided-rise-share-reverses | - | plan | no effect (+0.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-03.c1_up-run-fades-next-day, 091-03.c2_up-run-fades-over-week; 7.g: no ideas: Across about fifteen angles (the run and share of up bars, past 4h/1-day/3-day/60-day returns, range, close position, volatility ratio, trend, wide-bar direction, year, coin, half of the windows, and trade duration), no pattern stood out beyond the t of 2–3.5 expected by chance from so many cuts. The only candidates, the rising-market dip (F5) and the wide-bar rebound (F6), are ungraded or carried by one period, and they repeat long strategies the map already holds. | 2.12 | 17.9 |
| 092-01.e1.e1.e1_long-run-pause-continues | 092-01.e1.e1_calm-run-pause-ten-days | plan | confirmed (+3.04) | profitable enough | - | - | 0.30 | 37.9 |
| 092-01.e1.e2.e1_up-bar-count-continuation | 092-01.e1.e2_shallow-pause-after-climb | plan | confirmed (+2.59) | profitable enough | - | - | 0.30 | 38.2 |
| 092-01.e1.e1.e2_calm-long-run-pause-continuation | 092-01.e1.e1_calm-run-pause-ten-days | missing-components | - | - | - | - | 0.13 | 1.0 |
| 091-03.c1_up-run-fades-next-day | 091-03_one-sided-rise-share-reverses | plan | inconclusive (+3.03) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 091-03.c1.b1_large-unbroken-rise-fades; 7.g: no ideas: The only graded pattern that stands out, a fade after a large one-day rise in a falling agitated market (F3), repeats the bounce-fade strategies the profile map already holds there (falling agitated short: 074-01.g1.d1, 060-01.g1.d2.d1 and the 074-01 family). The rising agitated reversal (F4) is the held rebound-after-falls family. The run-length effect itself is neither graded (F1) nor steady across years (F2). The empty choppy agitated short cell shows no signal on 114 cases (F6), and hour and weekday show nothing beyond chance (F7). So no new pattern here earns an idea. | 1.34 | 18.5 |
| 091-03.c1.b1_large-unbroken-rise-fades | 091-03.c1_up-run-fades-next-day | plan | no effect (-0.84) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-03.c1.b1.c1_falling-market-one-day-bounce-fades, 091-03.c1.b1.c2_agitated-downtrend-bounce-fades, 091-03.c1.b1.c3_big-up-bar-fades; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.25 | 19.5 |
| 093-01_rising-wide-bar-continuation | - | plan | confirmed (+3.86) | not profitable enough (failed: Sharpe minus holding's Sharpe) | - | 7.d: 093-01.d1_rising-excess-width-bar-lift, 093-01.d2_rising-wide-bar-closing-high, 093-01.d3_rising-wide-bar-four-day-lift; 7.g: 093-01.g2_rising-wide-indecisive-bar-lift | 1.36 | 20.6 |
| 094-01_rising-narrow-bar-fade | - | plan | confirmed (+3.10) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.g: 094-01.g1_rising-agitated-quiet-bar-fade | 0.91 | 18.8 |

## Consumption
17 ideas, 18.05 USD, 366.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.02 | 13.7 |
| step4_backtest | 0.00 | 257.2 |
| step5_verdict | 2.96 | 11.5 |
| step6_check | 0.00 | 1.1 |
| chart_files | 0.00 | 0.7 |
| step7_7.g | 4.96 | 15.3 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.67 | 2.0 |
| step7_7.b | 0.90 | 2.2 |
| step7_7.e | 1.82 | 5.5 |
| step7_7.c | 3.73 | 12.1 |
| common_record | 0.00 | 42.4 |
| similarity_check | 0.00 | 0.7 |
| portfolio_update | 0.00 | 2.1 |
