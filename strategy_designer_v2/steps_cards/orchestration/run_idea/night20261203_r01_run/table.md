# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 096-01_rejected-high-shadow-decline | - | plan | no effect (-1.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising agitated markets, rejected new highs, longer shadows and heavy-volume pushes are followed by continued rises (F1, F2, F5), or at most by a flat drift where the push is most extended (F6), never by a fall a short could capture, so the theme's effect is not in the data on the short side. | 2.15 | 10.6 |
| 096-02_rejected-high-volume-decline | - | plan | inconclusive (-0.10) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. Rejected new-high days in rising agitated markets are followed by rises, which grow with the rejection rather than with a fall (F2, F4), with no volume grading (F3) and no coin or year where a short pays (F5), so no short idea on this theme is worth testing. | 0.75 | 9.2 |
| 096-03_rejection-times-volume-decline | - | missing-components | - | - | - | - | 0.08 | 0.4 |
| 094-01.g1_rising-agitated-quiet-bar-fade | 094-01_rising-narrow-bar-fade | plan | inconclusive (+1.26) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. Narrow 4-hour bars in rising agitated markets are followed by next-day moves indistinguishable from the coin's drift (F2, F3). The lag does not grow as the bar narrows (F1). The few positive pockets change sign across coins, years, windows and grid offsets (F4, F5), so neither more coins nor a narrower condition would turn this into a graded short.; 7.g: no ideas: In rising agitated markets, no short-side pattern stands out. I looked at bar range, close location, bar return, past 1-, 3-, 7- and 14-day returns, distance to the 14-day high and low, volatility level, volume, hour, weekday, year, coin, window, the book's best and worst days, and the trades. Quiet bars show no lag, and the one consistent gradient is the long-side continuation the map already holds (F1, F3–F5). | 1.07 | 31.6 |
| 064-01.g2_rising-agitated-volume-growth-fades | 064-01_rising-agitated-volume-shrink-rises | plan | no effect (+0.31) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 064-01.g2.c1_early-phase-volume-growth-fades, 064-01.g2.c2_volume-growth-fades-over-weeks; 7.g: no ideas: In rising agitated markets, no short-side pattern stands out from chance (the tested volume ratio reached only t −1.34 on 73 days, and short coin-days lost 0.17 % a day), and the only near-significant patterns are long continuation that the regime map already holds. | 1.02 | 9.4 |

## Consumption
5 ideas, 5.07 USD, 61.2 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.59 | 3.8 |
| step4_backtest | 0.00 | 48.0 |
| step5_verdict | 0.79 | 2.8 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.74 | 1.9 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.75 | 1.6 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 1.19 | 2.9 |
