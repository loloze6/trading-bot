# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 133-01_down-day-volume-share-fall | - | plan | no effect (+0.69) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 133-01.c1_down-volume-share-three-day-fall | 2.03 | 11.5 |
| 133-02_down-day-volume-weight-fall | - | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-02.b1_down-volume-skew-more-coins | 0.64 | 13.3 |
| 133-04_absorbed-supply-drift-fall | - | plan | inconclusive (-1.64) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-04.b1_down-volume-share-ten-day-fall, 133-04.b2_down-volume-share-five-day-fall | 0.67 | 12.6 |
| 126-02.e3.e1.e1_light-volume-rise-fades | 126-02.e3.e1_heavy-day-move-size-continues | untestable | - | - | - | - | 0.07 | 0.2 |
| 133-02.b1_down-volume-skew-more-coins | 133-02_down-day-volume-weight-fall | plan | inconclusive (+1.31) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The test already used all the data available (F1), and the explore half shows no part of it where the effect is clearly present: no skew quintile, horizon, prior-return tercile or sizable coin reaches t 2 with enough cases (F2 to F6). On this data the theme's effect is not in the data beyond a weak, uncertain lean. | 0.66 | 12.0 |
| 133-04.b1_down-volume-share-ten-day-fall | 133-04_absorbed-supply-drift-fall | plan | inconclusive (-1.58) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-04.b1.b1_down-volume-share-more-coins | 0.52 | 11.6 |
| 133-04.b2_down-volume-share-five-day-fall | 133-04_absorbed-supply-drift-fall | plan | inconclusive (+3.14) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 133-04.b2.b1_down-volume-share-more-coins, 133-04.b2.b2_down-volume-share-ten-day-fall; 7.g: no ideas: The one pattern that stands out (F1, F2: rising calm coins far below their recent high keep falling, near it keep rising) is already held on the rising calm short side by the map's nearness-to-high strategies, and its short half alone is not significant. The brief's down-volume share (F3) and every other angle looked at (F4, F5) cannot be told from chance. | 1.29 | 12.7 |
| 129-01_calm-uptrend-thin-up-day-fades | - | plan | inconclusive (+1.65) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 129-01.b1_thin-up-day-fade-wider; 7.g: no ideas: The idea's thin-volume effect is absent or reversed (F1, F2), and the only robust pattern (F3) is mostly long continuation near highs. Its short half (F4) is weak on its own and repeats strategies the map already holds in rising calm on both sides (058-03.b1.d2.e1 "calm rise signed average distance", 058-02.b1.b2.b1.b2.b1 "calm rising range position"). I looked at volume ratio, day size, 3-, 10- and 20-day returns, 20-day-high nearness, 20-day-mean stretch, close location, range width, volatility level, weekday, coin and window, at 1-, 3- and 5-day horizons. | 1.19 | 13.2 |
| 133-03_shift-to-down-volume-fall | - | plan | no effect (+0.87) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising calm markets, a shift of volume onto down days, at any horizon from 2 to 20 days and as a shift or as a level, is not followed by falls a short could earn. The only graded effect is that volume concentrated on up days precedes further rises, which is a long effect outside this research's short side (F1, F3, F4, F7).; 7.g: no ideas: Over about 150 slices (20 bar features × 1-, 2- and 3-day horizons × quintiles and slopes, plus weekday, coin and window), no short-side pattern in rising calm bars stands out from chance. The best t values (-2.0 to -2.6 in F3 to F5) each hold at one horizon only and vanish at the next. The idea's measured move is -0.02 % per 2 days against a 0.30 % trade cost and a -0.28 % drift against the short, so no follow-up on this sample would pay. | 2.72 | 13.0 |
| 129-02_calm-uptrend-repeated-thin-up-days | - | plan | no effect (+0.78) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 129-02.c1_thin-up-day-next-day-fade; 7.g: no ideas: After checking many angles, the only short-side pattern in rising calm, a 20-day pullback continuing down (F3, F4), does not stand out from chance (t at most 1.78 with each day's cases taken together, and its sign flips by year and coin). The clear patterns (F1, F2) point long, toward continuation the regime map already holds. | 1.38 | 13.2 |
| 130-02_aged-calm-uptrend-gives-back | - | missing-components | - | - | - | - | 0.08 | 0.3 |
| 131-03_calm-uptrend-raw-down-day-continues | - | plan | no effect (+0.82) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 131-03.c1_calm-uptrend-up-day-giveback; 7.g: no ideas: The one pattern that stands out (F1, F2) is the short leg of the nearness-to-high and range-position ideas the regime map already holds in rising calm short (034-01, 035-01.b1, 058-02.b1.b2.b1.b2.b1). It is also unstable across years (F3), and the brief's own raw-day-return effect is not in the data (F5); I looked at 11 bar features, 3 horizons, 3 lookbacks, 7 grid offsets, weekdays, coins, years and the book's gain by depth below the recent high (F6). | 1.26 | 12.9 |

## Consumption
12 ideas, 12.52 USD, 126.6 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 3.60 | 4.5 |
| step4_backtest | 0.00 | 99.8 |
| step5_verdict | 1.97 | 6.2 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 2.29 | 5.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 2.23 | 5.3 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 2.42 | 4.9 |
