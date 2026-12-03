# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 096-01_rejected-high-shadow-decline | - | plan | no effect (-1.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising agitated markets, rejected new highs, longer shadows and heavy-volume pushes are followed by continued rises (F1, F2, F5), or at most by a flat drift where the push is most extended (F6), never by a fall a short could capture, so the theme's effect is not in the data on the short side. | 2.15 | 10.6 |
| 096-02_rejected-high-volume-decline | - | plan | inconclusive (-0.10) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. Rejected new-high days in rising agitated markets are followed by rises, which grow with the rejection rather than with a fall (F2, F4), with no volume grading (F3) and no coin or year where a short pays (F5), so no short idea on this theme is worth testing. | 0.75 | 9.2 |
| 096-03_rejection-times-volume-decline | - | missing-components | - | - | - | - | 0.08 | 0.4 |
| 094-01.g1_rising-agitated-quiet-bar-fade | 094-01_rising-narrow-bar-fade | plan | inconclusive (+1.26) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. Narrow 4-hour bars in rising agitated markets are followed by next-day moves indistinguishable from the coin's drift (F2, F3). The lag does not grow as the bar narrows (F1). The few positive pockets change sign across coins, years, windows and grid offsets (F4, F5), so neither more coins nor a narrower condition would turn this into a graded short.; 7.g: no ideas: In rising agitated markets, no short-side pattern stands out. I looked at bar range, close location, bar return, past 1-, 3-, 7- and 14-day returns, distance to the 14-day high and low, volatility level, volume, hour, weekday, year, coin, window, the book's best and worst days, and the trades. Quiet bars show no lag, and the one consistent gradient is the long-side continuation the map already holds (F1, F3–F5). | 1.07 | 31.6 |
| 064-01.g2_rising-agitated-volume-growth-fades | 064-01_rising-agitated-volume-shrink-rises | plan | no effect (+0.31) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 064-01.g2.c1_early-phase-volume-growth-fades, 064-01.g2.c2_volume-growth-fades-over-weeks; 7.g: no ideas: In rising agitated markets, no short-side pattern stands out from chance (the tested volume ratio reached only t −1.34 on 73 days, and short coin-days lost 0.17 % a day), and the only near-significant patterns are long continuation that the regime map already holds. | 1.02 | 9.4 |
| 064-01.g2.c1_early-phase-volume-growth-fades | 064-01.g2_rising-agitated-volume-growth-fades | plan | no effect (-1.00) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 064-01.g2.c1.c1_early-phase-volume-growth-falls, 064-01.g2.c1.c2_volume-surge-fades-rising-market; 7.g: no ideas: I looked at volume growth, short-term returns over 1, 5 and 10 days, volatility, range, close location, distance to the 20-day high, age in the regime, weekday, year, coin and the book's sides. No short-side pattern in rising agitated markets reached t 2 (best t -1.64, after about 21 tests), so none is a finding to build a short idea on. | 1.11 | 10.1 |
| 064-01.g2.c2_volume-growth-fades-over-weeks | 064-01.g2_rising-agitated-volume-growth-fades | plan | inconclusive (+1.70) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 064-01.g2.c2.b1_volume-growth-fades-more-coins, 064-01.g2.c2.b2_volume-growth-fades-over-40-days; 7.g: no ideas: Every short-side pattern looked at in rising agitated markets stays inside what about 60 tests would throw up by chance. These were returns, z-scores, nearness to the high, range, close position, volume change over 7, 14 and 30 days, and realised volatility, at 5, 10 and 20 days, by coin, year and weekday. Volume growth (F1) is the tested idea itself with a t under 2. High volatility (F3, F4) is ungraded and changes sign by coin. The one stronger pattern (F8) is long, off this research's side. | 1.08 | 9.5 |
| 064-01.g2.c2.b1_volume-growth-fades-more-coins | 064-01.g2.c2_volume-growth-fades-over-weeks | plan | inconclusive (+1.70) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 064-01.g2.c2.b1.b1_grown-volume-short-only, 064-01.g2.c2.b1.b2_grown-volume-forty-day-fade; 7.g: no ideas: Across 6 features, 3 horizons and 2 regimes (about 36 combinations, each over every grid offset with the cases of one day taken together), nothing in rising agitated markets on the short side stood out from chance. The volume pattern stayed near t -1.2 (F2), the only stable short-side pattern is already held (F4), and the regime's upward drift itself works against shorts (F1). | 1.05 | 9.7 |
| 064-01.g2.c2.b2_volume-growth-fades-over-40-days | 064-01.g2.c2_volume-growth-fades-over-weeks | plan | confirmed (+3.34) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.g: 0 ideas, 1 discoveries (2 explorations) | 0.76 | 8.5 |

## Consumption
9 ideas, 9.06 USD, 99.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.92 | 5.5 |
| step4_backtest | 0.00 | 73.3 |
| step5_verdict | 1.54 | 5.2 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 2.45 | 6.4 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 1.53 | 3.9 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.c | 1.61 | 4.1 |
| similarity_check | 0.00 | 0.1 |
