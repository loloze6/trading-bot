# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 091-01_up-run-length-reverses-falling | - | plan | no effect (+1.25) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-01.c1_long-up-runs-keep-rising | 0.71 | 17.5 |
| 091-02_up-run-gain-given-back | - | plan | no effect (-0.69) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-02.c1_up-run-gain-fades-in-a-day | 0.70 | 16.9 |
| 091-03_one-sided-rise-share-reverses | - | missing-components | - | - | - | - | 0.07 | 0.4 |
| 091-01.c1_long-up-runs-keep-rising | 091-01_up-run-length-reverses-falling | plan | mismatch | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar, Trades per day) | - | 7.g: 091-01.c1.g1_brief-relief-run-fades | 0.78 | 17.6 |
| 091-02.c1_up-run-gain-fades-in-a-day | 091-02_up-run-gain-given-back | plan | no effect (+0.36) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: The theme's fade after up runs in falling coins shows only in the largest runs of the earlier windows (2018-2019, F3, F4). It reverses over the full sample to a small rise against the short (+0.16 %, strength 0.023, F2). It sits in no profile, run length or horizon that a short-only trader could act on (F5, F6), so the theme's effect is not in the data.; 7.g: no ideas: The only patterns that stand out are already held by the map (F2, F3, F4 and F5 repeat the falling-calm and falling-agitated cells), the theme's graded run effect is absent (F1), and the one robust new pattern is an ungraded time-of-day effect too small to cover a trade (F6). So none supports a new graded idea, on the theme or off it. | 1.13 | 18.9 |
| 091-01.c1.g1_brief-relief-run-fades | 091-01.c1_long-up-runs-keep-rising | plan | no effect (+0.87) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Mean daily return, on days in a position, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 091-01.c1.g1.c1_small-relief-rise-fades, 091-01.c1.g1.c2_brief-relief-fades-altcoins; 7.g: 0 ideas, 1 discoveries (3 explorations) | 1.43 | 26.1 |
| 092-01_long-up-run-pause-continues | - | plan | no effect (-0.47) | profitable enough | - | 7.c: 092-01.c1_falling-market-long-run-pause-continues, 092-01.c2_short-relief-bounce-resumes-falling, 092-01.c3_shallow-up-run-fades-next-day; 7.e: 092-01.e1_calm-uptrend-run-pause-continues; 7.g: 092-01.g1_falling-market-long-run-continuation | 1.64 | 19.7 |

## Consumption
7 ideas, 6.44 USD, 117.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.91 | 5.9 |
| step4_backtest | 0.00 | 92.2 |
| step5_verdict | 1.13 | 4.4 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.3 |
| step7_7.g | 1.94 | 6.2 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.46 | 1.1 |
| step7_7.c | 1.99 | 6.6 |
