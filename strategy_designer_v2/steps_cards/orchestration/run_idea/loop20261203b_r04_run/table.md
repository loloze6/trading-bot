# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_days-since-new-low-rise | - | missing-components | - | - | - | - | 1.04 | 0.3 |
| 051-02_falling-agitated-range-scaled-next-day-rebound | - | plan | no effect (+0.70) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 051-02.c1_wide-violent-fall-rebounds, 051-02.c2_scaled-fall-two-day-rebound | 0.69 | 10.0 |
| 102-02_days-since-lowest-close-rise | - | missing-components | - | - | - | - | 0.12 | 0.5 |
| 047-03_falling-agitated-range-scaled-rebound | - | plan | no effect (+0.38) | profitable enough | - | 7.c: 047-03.c1_ranked-fall-rebound-falling-agitated, 047-03.c2_two-day-range-scaled-rebound; 7.e: 047-03.e1_sharp-fall-next-day-rebound, 047-03.e2_scaled-fall-two-day-rebound | 1.15 | 11.3 |
| 048-06_falling-agitated-down-week-rebound | - | plan | no effect (+0.87) | not profitable enough (failed: Calmar) | - | 7.c: 048-06.c1_down-week-rebound-over-ten-days, 048-06.c2_up-week-continuation-in-downtrends | 0.64 | 9.9 |
| 047-03.e1_sharp-fall-next-day-rebound | 047-03_falling-agitated-range-scaled-rebound | plan | no effect (+0.83) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 047-03.e1.c1_ranged-fall-three-day-rebound, 047-03.e1.c2_volatility-scaled-fall-two-day-rebound | 0.70 | 10.0 |
| 047-03.e2_scaled-fall-two-day-rebound | 047-03_falling-agitated-range-scaled-rebound | plan | no effect (+0.09) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 047-03.e2.c1_scaled-fall-next-day-rebound | 0.70 | 10.2 |

## Consumption
7 ideas, 5.04 USD, 52.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 1.60 | 3.0 |
| step4_backtest | 0.00 | 38.5 |
| step5_verdict | 0.95 | 3.3 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.00 | 0.0 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.e | 0.45 | 1.3 |
| step7_7.c | 2.04 | 5.6 |
