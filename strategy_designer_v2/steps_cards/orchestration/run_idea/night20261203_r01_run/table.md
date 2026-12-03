# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 096-01_rejected-high-shadow-decline | - | plan | no effect (-1.54) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: no ideas: In rising agitated markets, rejected new highs, longer shadows and heavy-volume pushes are followed by continued rises (F1, F2, F5), or at most by a flat drift where the push is most extended (F6), never by a fall a short could capture, so the theme's effect is not in the data on the short side. | 2.15 | 10.6 |
| 096-02_rejected-high-volume-decline | - | plan | inconclusive (-0.10) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. Rejected new-high days in rising agitated markets are followed by rises, which grow with the rejection rather than with a fall (F2, F4), with no volume grading (F3) and no coin or year where a short pays (F5), so no short idea on this theme is worth testing. | 0.75 | 9.2 |
| 096-03_rejection-times-volume-decline | - | missing-components | - | - | - | - | 0.08 | 0.4 |

## Consumption
3 ideas, 2.98 USD, 20.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.42 | 2.9 |
| step4_backtest | 0.00 | 13.5 |
| step5_verdict | 0.41 | 1.4 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.b | 0.38 | 0.6 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.78 | 1.6 |
