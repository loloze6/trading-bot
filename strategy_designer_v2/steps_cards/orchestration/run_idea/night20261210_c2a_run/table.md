# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 122-01_heavy-volume-up-day-continues | - | plan | confirmed (+2.86) | profitable enough | - | - | 0.29 | 41.3 |
| 122-02_heavy-volume-multiday-rise-continues | - | plan | no effect (+0.97) | profitable enough | - | 7.c: 122-02.c1_up-day-volume-calm-continuation, 122-02.c2_agitated-heavy-volume-rise-exhaustion; 7.e: 122-02.e1_rising-market-swing-scaled-continuation | 1.34 | 17.4 |
| 122-03_up-day-volume-share-continues | - | plan | inconclusive (+1.47) | profitable enough | - | 7.b: 122-03.b1_up-volume-share-more-coins; 7.e: 122-03.e3_calm-uptrend-volume-surge-continues | 1.22 | 16.6 |
| 122-02.e1_rising-market-swing-scaled-continuation | 122-02_heavy-volume-multiday-rise-continues | plan | no effect (+0.93) | profitable enough | - | 7.c: 122-02.e1.c1_swing-scaled-rise-ten-days, 122-02.e1.c2_calm-rising-swing-continuation; 7.e: 122-02.e1.e1_agitated-uptrend-volume-exhaustion-fade | 1.15 | 16.5 |
| 122-03.e3_calm-uptrend-volume-surge-continues | 122-03_up-day-volume-share-continues | plan | confirmed (+2.77) | profitable enough | - | - | 0.28 | 32.7 |
| 126-01_calm-uptrend-heavy-up-day-continues | - | plan | inconclusive (+1.08) | profitable enough | - | 7.b: 126-01.b1_calm-uptrend-volume-burst; 7.e: 0 ideas, 2 discoveries (2 explorations) | 1.36 | 13.0 |
| 127-01_early-rise-heavy-volume-continues | - | plan | inconclusive (+1.82) | profitable enough | - | 7.b: 127-01.b1_stretched-heavy-burst-continues; 7.e: 127-01.e1_stretched-heavy-volume-continues | 1.11 | 13.0 |
| 126-02_calm-uptrend-repeated-heavy-up-days | - | plan | mismatch | profitable enough | - | 7.e: 126-02.e3_single-heavy-up-day-continues | 0.92 | 12.7 |
| 127-02_heavy-volume-less-stretch-rises | - | plan | no effect (-0.90) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 127-02.c1_stretched-volume-burst-extends, 127-02.c2_stretched-burst-short-continuation | 0.68 | 11.8 |
| 127-03_early-rise-volume-spell-continues | - | plan | no effect (-2.11) | profitable enough | - | 7.c: 127-03.c1_stretched-quiet-rise-continues, 127-03.c2_stretched-burst-rise-continues; 7.e: 127-03.e1_stretched-rise-volume-burst-continues | 1.15 | 13.1 |
| 127-01.e1_stretched-heavy-volume-continues | 127-01_early-rise-heavy-volume-continues | plan | inconclusive (+2.49) | profitable enough | - | 7.b: 127-01.e1.b1_heavy-volume-stretch-grades-continuation, 127-01.e1.b2_stretched-heavy-volume-five-days; 7.e: 127-01.e1.e1_stretched-heavy-volume-next-day | 1.23 | 13.4 |
| 127-03.e1_stretched-rise-volume-burst-continues | 127-03_early-rise-volume-spell-continues | plan | confirmed (+2.66) | profitable enough | - | - | 0.30 | 31.4 |
| 126-02.e3_single-heavy-up-day-continues | 126-02_calm-uptrend-repeated-heavy-up-days | plan | inconclusive (+1.80) | profitable enough | - | 7.b: 126-02.e3.b1_heavy-up-day-continuation-more-coins; 7.e: 126-02.e3.e1_heavy-day-move-size-continues | 1.31 | 13.4 |
| 122-02.e1.e1_agitated-uptrend-volume-exhaustion-fade | 122-02.e1_rising-market-swing-scaled-continuation | untestable | - | - | - | - | 0.10 | 0.5 |
| 126-02.e3.e1_heavy-day-move-size-continues | 126-02.e3_single-heavy-up-day-continues | plan | inconclusive (+1.22) | profitable enough | - | 7.b: 126-02.e3.e1.b1_heavy-day-move-more-coins; 7.e: 126-02.e3.e1.e1_light-volume-rise-fades, 126-02.e3.e1.e2_up-day-volume-graded-continuation | 1.00 | 12.6 |
| 127-01.e1.e1_stretched-heavy-volume-next-day | 127-01.e1_stretched-heavy-volume-continues | plan | no effect (+0.97) | profitable enough | - | 7.c: 127-01.e1.e1.c1_rising-heavy-volume-continuation, 127-01.e1.e1.c2_volume-graded-next-day-continuation; 7.e: 127-01.e1.e1.e1_rising-above-mean-volume-continuation | 1.17 | 13.0 |
| 126-02.e3.e1.e1_light-volume-rise-fades | 126-02.e3.e1_heavy-day-move-size-continues | untestable | - | - | - | - | 0.07 | 0.2 |
| 127-01.e1.e1.e1_rising-above-mean-volume-continuation | 127-01.e1.e1_stretched-heavy-volume-next-day | plan | confirmed (+3.17) | profitable enough | - | - | 0.28 | 31.3 |

## Consumption
18 ideas, 14.96 USD, 303.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.76 | 8.0 |
| step4_backtest | 0.00 | 175.3 |
| step5_verdict | 3.24 | 10.6 |
| step6_check | 0.00 | 0.9 |
| chart_files | 0.00 | 0.3 |
| common_record | 0.00 | 71.7 |
| similarity_check | 0.00 | 0.5 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.c | 2.08 | 5.0 |
| step7_7.d | 0.00 | 0.2 |
| step7_7.b | 2.30 | 5.4 |
| step7_7.e | 5.58 | 13.0 |
| portfolio_update | 0.00 | 13.0 |
