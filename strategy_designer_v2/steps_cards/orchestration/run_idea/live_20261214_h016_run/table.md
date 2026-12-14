# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 061-01_choppy-agitated-high-close-fade | - | plan | no effect (-0.27) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 061-01.c1_high-close-fades-next-day, 061-01.c2_wide-high-close-day-fades, 061-01.c3_up-day-high-close-reverses | 2.08 | 11.5 |
| 132-01_sharp-rally-fades-in-range | - | plan | inconclusive (+1.04) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 132-01.b1_sharp-rally-fade-more-coins, 132-01.b2_heavy-volume-rally-fades-five-days | 0.89 | 11.5 |
| 132-02_heavy-volume-rally-fades-more | - | plan | inconclusive (+1.04) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: no ideas: The theme's effect is not in the data. Sharp rallies in choppy agitated markets do not fade at any horizon consistently (F2, F3) and lean toward further rises (F4). Heavier volume does not make the fade larger (F1, F5). No coin, period or side carries a clear effect to narrow to (F6). With the volume grading going the wrong way, more data would not turn this into a confirmation.; 7.g: 132-02.g1_heavy-volume-rally-next-day-fade | 1.35 | 12.9 |
| 039-02.d3_choppy-market-high-close-giveback | 039-02_agitated-high-close-next-day-giveback | plan | inconclusive (+1.71) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 039-02.d3.b1_choppy-high-close-giveback-more-coins | 0.65 | 11.0 |

## Consumption
4 ideas, 4.97 USD, 46.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.58 | 1.6 |
| step4_backtest | 0.00 | 37.0 |
| step5_verdict | 0.87 | 3.0 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.59 | 1.0 |
| step7_7.a | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.0 |
| step7_7.b | 1.36 | 2.9 |
| step7_7.e | 0.00 | 0.0 |
| step7_7.c | 0.57 | 1.0 |
