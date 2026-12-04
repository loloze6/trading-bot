# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_days-since-new-low-rise | - | missing-components | - | - | - | - | 0.06 | 0.2 |
| 107-01_climax-volume-fade-rebound | - | missing-components | - | - | - | - | 0.16 | 0.7 |
| 102-02_days-since-lowest-close-rise | - | missing-components | - | - | - | - | 0.06 | 0.2 |
| 107-02_climax-volume-quick-normalisation | - | missing-components | - | - | - | - | 0.08 | 0.3 |
| 103-01.e1_aged-agitated-decline-ten-day-rebound | 103-01_aged-falling-agitated-stretch-rise | plan | no effect (+0.29) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-01.e1.c1_aged-agitated-decline-five-day-rebound, 103-01.e1.c2_month-old-agitated-decline-rebounds | 0.80 | 11.0 |
| 103-03.e1_falling-agitated-stretch-age-rebound | 103-03_aged-agitation-decline-rise | plan | no effect (+0.45) | not profitable enough (failed: Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-03.e1.c1_stretch-age-five-day-rebound, 103-03.e1.c2_stretch-age-three-day-rebound | 0.66 | 10.8 |
| 103-03.e2_aged-decline-rebound-agitated | 103-03_aged-agitation-decline-rise | plan | no effect (-0.24) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-03.e2.c1_aged-decline-rebound-ten-days, 103-03.e2.c2_old-agitated-stretch-rebounds; 7.g: no ideas: Across eleven gradings of the in-regime bars and the weekday splits, the best was the stretch's age itself (p 0.076 on 71 cases over 42 days, which is the brief's tested effect again). Nothing passes the bar that this many angles demands, and no move per case approaches the 0.34 % cost per trade with a usable t, so no finding supports a new idea. | 1.06 | 9.9 |
| 105-01_fresh-low-agitated-rebound | - | missing-components | - | - | - | - | 0.07 | 0.2 |
| 105-02_fresh-lowest-close-rebound | - | missing-components | - | - | - | - | 0.07 | 0.2 |
| 034-01.b2.b1_falling-agitated-fall-three-day-rebound | 034-01.b2_falling-agitated-fall-rebound | plan | confirmed (+2.56) | profitable enough | - | 7.g: 034-01.b2.b1.g1_wide-down-day-rebound | 0.80 | 25.2 |

## Consumption
10 ideas, 3.81 USD, 58.8 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.85 | 3.5 |
| step4_backtest | 0.00 | 31.8 |
| step5_verdict | 0.73 | 2.4 |
| step6_check | 0.00 | 0.1 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.91 | 1.9 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.b | 0.00 | 0.0 |
| step7_7.e | 0.00 | 0.1 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.c | 1.32 | 3.1 |
| common_record | 0.00 | 12.9 |
| similarity_check | 0.00 | 0.1 |
| portfolio_update | 0.00 | 2.6 |
