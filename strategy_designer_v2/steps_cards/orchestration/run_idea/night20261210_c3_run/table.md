# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 122-02_floor-break-small-swings | - | plan | no effect (-0.73) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-02.c1_floor-break-slides-slowly, 122-02.c2_20-day-floor-20-day-slide | 0.73 | 13.4 |
| 122-03_floor-break-after-many-tests | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 101-01.b1_slip-from-high-more-coins | 101-01_slip-from-high-weeks-decline | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 101-01.b1.b1_slip-from-high-ten-days; 7.g: 101-01.b1.g1_deep-slip-ten-day-fall | 1.29 | 15.1 |
| 101-01.b2_deep-slip-ten-day-decline | 101-01_slip-from-high-weeks-decline | plan | no effect (-0.64) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 101-01.b2.c1_deep-slip-five-day-decline, 101-01.b2.c2_deep-slip-three-week-decline, 101-01.b2.c3_absolute-depth-slip-decline; 7.g: 101-01.b2.g1_forty-day-high-slip-decline | 1.12 | 14.9 |
| 101-02_slip-from-high-staged-slide | - | plan | inconclusive (+1.32) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 101-02.b1_peak-slip-all-coins; 7.g: 101-02.g1_deep-slip-ten-day-slide | 1.12 | 15.9 |
| 101-02.b1_peak-slip-all-coins | 101-02_slip-from-high-staged-slide | plan | no effect (+0.48) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 101-02.b1.c1_calm-uptrend-slip-next-ten-days, 101-02.b1.c2_calm-uptrend-slip-twenty-days; 7.g: 101-02.b1.g1_calm-uptrend-raw-slip-continuation | 1.14 | 14.8 |
| 101-01.b1.b1_slip-from-high-ten-days | 101-01.b1_slip-from-high-more-coins | plan | no effect (-0.86) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 101-01.b1.b1.c1_weak-month-keeps-falling, 101-01.b1.b1.c2_slip-from-high-twenty-days; 7.g: 101-01.b1.b1.g1_calm-uptrend-low-range-position, 101-01.b1.b1.g2_absolute-usual-move-slip, 101-01.b1.b1.g3_calm-uptrend-weak-month-fades | 1.13 | 14.7 |
| 096-02.c2.g2_calm-uptrend-wide-day-decline | 096-02.c2_calm-uptrend-ten-day-slide-continues | plan | no effect (-0.70) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: The theme's effect is not in the data. In rising calm markets, wider low-closing down days are followed by a rebound that grows with the width (F2, F3), the same holds in rising agitated markets (F4), and the short side loses to the drift (F6), so nothing on the theme supports a short position.; 7.g: no ideas: The brief's situation (a wide down day closing near its low in a rising calm market) is followed by no graded decline at any horizon (F4, F5), so its effect is not in the data. The one pattern that stands out, that deeper pullbacks below the 20-day high do worse (F1, F2), is mostly carried by near-high coins rising, is weak on the short side, and only repeats nearness-to-high ideas the map already holds on both sides in rising calm (034-01, 034-01.b1, 035-01.b1, 058-02.b1.b2.b1.b2.b1). | 1.17 | 15.7 |
| 096-02.c2.g3_calm-uptrend-swing-expansion-decline | 096-02.c2_calm-uptrend-ten-day-slide-continues | plan | no effect (-0.76) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising calm markets the brief's shock days and swing expansions are followed by a rebound that grows with the shock (F4, F5), and the same holds in agitated uptrends (F6). Nothing in the data supports a short on this theme (F1, F2, F7), so the theme's effect is not in the data for the short side this research is limited to.; 7.g: no ideas: The brief's effect is not in the data (F1, F2). The only pattern that clearly stands out, decline graded by depth under the 20-day high (F3, F4), repeats the nearness-to-high and range-position ideas already held in rising calm on the short side (034-01, 035-01.b1, 058-02.b1.b2.b1.b2.b1), so it is not a discovery. | 1.10 | 15.8 |
| 122-01_floor-break-after-long-quiet | - | plan | no effect (-0.68) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 122-01.c1_floor-break-slides-slowly | 1.99 | 15.8 |

## Consumption
10 ideas, 10.90 USD, 136.7 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.24 | 5.0 |
| step4_backtest | 0.00 | 107.6 |
| step5_verdict | 1.85 | 6.2 |
| step6_check | 0.00 | 0.3 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 2.99 | 7.8 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 0.94 | 2.1 |
| step7_7.c | 2.88 | 7.2 |
