# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 096-01_wide-low-close-day-continues-down | - | plan | no effect (+0.33) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising calm markets, wide low-closing down days are followed by a rebound over 1–3 days (F2, F4), and the regime's own rise works against every short (F5). The only sign of a graded 5-day decline flips with the sampling grid and rests on 11 cases (F3, F4), so the theme's short-side effect is not in the data. | 0.71 | 9.7 |
| 096-02_large-fall-against-swing-continues | - | plan | no effect (-0.42) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 096-02.c1_shock-decline-over-weeks, 096-02.c2_calm-uptrend-ten-day-slide-continues; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.49 | 11.3 |
| 097-01_return-swing-widening-precedes-decline | - | plan | no effect (-0.81) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 097-01.c1_swing-widening-ten-day-decline, 097-01.c2_downside-swing-widening-decline; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.06 | 9.9 |
| 098-02_up-day-high-close-giveback | - | plan | no effect (-0.67) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 098-02.c1_calm-uptrend-high-close-fade, 098-02.c2_high-close-give-back-three-days; 7.g: 098-02.g1_calm-uptrend-high-close-fade, 098-02.g2_light-volume-high-close-fade | 1.12 | 10.2 |
| 098-03_scaled-rise-two-day-giveback | - | plan | no effect (-0.46) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 098-03.c1_calm-uptrend-high-close-giveback, 098-03.c2_no-shadow-close-two-day-fade; 7.g: 098-03.g1_calm-uptrend-high-close-giveback, 098-03.g2_wide-day-high-close-fade | 1.25 | 10.5 |
| 058-02.g1.g1_rising-calm-dip-continues | 058-02.g1_choppy-agitated-dip-continues | plan | no effect (-0.05) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 058-02.g1.g1.c1_deep-20-day-slide-continues, 058-02.g1.g1.c2_rising-calm-dip-continues-10-days; 7.g: 058-02.g1.g1.g2_deep-calm-pullback-slides-further | 1.26 | 10.3 |
| 098-02.g1_calm-uptrend-high-close-fade | 098-02_up-day-high-close-giveback | plan | no effect (-0.94) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 098-02.g1.c1_calm-uptrend-up-day-high-close-fade, 098-02.g1.c2_calm-uptrend-high-close-three-day-fade; 7.g: 098-02.g1.g1_narrow-day-high-close-fade, 098-02.g1.g2_thin-volume-high-close-fade | 1.05 | 10.5 |
| 099-01_close-location-two-day-fade | - | plan | inconclusive (-1.20) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 099-01.b1_high-close-fade-more-coins; 7.g: 099-01.g1_weak-week-high-close-fade | 1.08 | 10.1 |
| 098-01_big-rise-high-close-giveback | - | plan | no effect (+0.06) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 098-01.c1_calm-uptrend-high-close-fade, 098-01.c2_moderate-rise-strong-close-giveback; 7.g: no ideas: In rising calm, short side, nothing stands out from chance after this many angles. The one strong-looking gradient (close location, t -2.72) reverses on the offset grid (t +1.09) and comes from low-close rebounds, a long-side effect outside this box, not from strong-close give-backs (-0.47 %, t -1.20). Angles looked at: close location, scaled rise, its product with close location, multi-day stretch, distance from highs and means, volatility ratio, range, streaks, wicks, body and weekday, over 1, 2, 3 and 5 days, by coin and by window. | 2.10 | 10.4 |
| 097-02_range-widening-precedes-decline | - | plan | no effect (-0.48) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising calm markets a widening daily range is followed by a rise above the coin's drift at every horizon from 1 to 10 days, on either past direction, and on no coin or window with a reliable fall (F1–F5). The brief's own failure case, "widening swings bring no fall beyond the coin's drift", is met, so the theme's short-side effect is not in the data.; 7.g: no ideas: Across the 12 bar features, the weekday, the coin, the year and the stretch-by-widening split, no short-side pattern in rising calm markets stood out from chance. The best one, a large one-day fall continuing (t -1.91), is weaker than what 12 angles produce by luck. | 1.12 | 10.2 |

## Consumption
10 ideas, 12.25 USD, 103.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.97 | 5.2 |
| step4_backtest | 0.00 | 67.9 |
| step5_verdict | 1.89 | 6.3 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 3.92 | 10.5 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 0.37 | 1.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.c | 4.11 | 11.3 |
