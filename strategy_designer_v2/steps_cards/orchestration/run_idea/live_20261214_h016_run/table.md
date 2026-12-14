# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 061-01_choppy-agitated-high-close-fade | - | plan | no effect (-0.27) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 061-01.c1_high-close-fades-next-day, 061-01.c2_wide-high-close-day-fades, 061-01.c3_up-day-high-close-reverses | 2.08 | 11.5 |
| 132-01_sharp-rally-fades-in-range | - | plan | inconclusive (+1.04) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 132-01.b1_sharp-rally-fade-more-coins, 132-01.b2_heavy-volume-rally-fades-five-days | 0.89 | 11.5 |

## Consumption
2 ideas, 2.97 USD, 23.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.40 | 0.9 |
| step4_backtest | 0.00 | 18.4 |
| step5_verdict | 0.43 | 1.4 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.0 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 0.58 | 1.1 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.57 | 1.0 |
