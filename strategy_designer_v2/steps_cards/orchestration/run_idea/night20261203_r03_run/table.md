# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 096-01_wide-low-close-day-continues-down | - | plan | no effect (+0.33) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising calm markets, wide low-closing down days are followed by a rebound over 1–3 days (F2, F4), and the regime's own rise works against every short (F5). The only sign of a graded 5-day decline flips with the sampling grid and rests on 11 cases (F3, F4), so the theme's short-side effect is not in the data. | 0.71 | 9.7 |
| 096-02_large-fall-against-swing-continues | - | plan | no effect (-0.42) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-02.c1_shock-decline-over-weeks, 096-02.c2_calm-uptrend-ten-day-slide-continues; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.49 | 11.3 |
| 097-01_return-swing-widening-precedes-decline | - | plan | no effect (-0.81) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 097-01.c1_swing-widening-ten-day-decline, 097-01.c2_downside-swing-widening-decline; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.06 | 9.9 |
| 098-01_big-rise-high-close-giveback | - | missing-components | - | - | - | - | 0.07 | 0.4 |
| 097-02_range-widening-precedes-decline | - | missing-components | - | - | - | - | 0.08 | 0.4 |
| 098-02_up-day-high-close-giveback | - | plan | no effect (-0.67) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 098-02.c1_calm-uptrend-high-close-fade, 098-02.c2_high-close-give-back-three-days; 7.g: 098-02.g1_calm-uptrend-high-close-fade, 098-02.g2_light-volume-high-close-fade | 1.12 | 10.2 |
| 098-03_scaled-rise-two-day-giveback | - | plan | no effect (-0.46) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 098-03.c1_calm-uptrend-high-close-giveback, 098-03.c2_no-shadow-close-two-day-fade; 7.g: 098-03.g1_calm-uptrend-high-close-giveback, 098-03.g2_wide-day-high-close-fade | 1.25 | 10.5 |
| 058-02.g1.g1_rising-calm-dip-continues | 058-02.g1_choppy-agitated-dip-continues | plan | no effect (-0.05) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 058-02.g1.g1.c1_deep-20-day-slide-continues, 058-02.g1.g1.c2_rising-calm-dip-continues-10-days; 7.g: 058-02.g1.g1.g2_deep-calm-pullback-slides-further | 1.26 | 10.3 |

## Consumption
8 ideas, 7.05 USD, 62.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.69 | 3.6 |
| step4_backtest | 0.00 | 40.8 |
| step5_verdict | 1.16 | 4.0 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 2.30 | 5.9 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.c | 2.90 | 7.8 |
