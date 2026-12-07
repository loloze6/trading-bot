# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_days-since-new-low-rise | - | plan | no effect (-1.93) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 102-01.c1_fresh-low-bounces-short, 102-01.c2_fresh-low-weekly-rebound | 0.71 | 13.2 |
| 110-01_lower-shadow-rebound-graded | - | plan | no effect (-0.45) | profitable enough | - | 7.c: 110-01.c1_sharp-fall-next-day-rebound, 110-01.c2_close-at-low-short-rebound; 7.e: 110-01.e1_aged-falling-agitated-rebound | 1.27 | 13.9 |
| 102-02_days-since-lowest-close-rise | - | plan | no effect (-0.00) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 102-02.c1_fresh-closing-low-rebound, 102-02.c2_fresh-low-five-day-rebound | 0.80 | 12.9 |
| 107-02_climax-volume-quick-normalisation | - | missing-components | - | - | - | - | 0.10 | 0.5 |
| 110-02_close-recovery-off-low | - | plan | no effect (-1.20) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 110-02.c1_weak-close-next-day-rebound, 110-02.c2_down-day-one-day-reversal | 0.67 | 12.7 |
| 110-01.e1_aged-falling-agitated-rebound | 110-01_lower-shadow-rebound-graded | plan | no effect (+0.13) | profitable enough | - | 7.c: 110-01.e1.c1_aged-falling-agitated-uncapped, 110-01.e1.c2_aged-stretch-next-day-rebound; 7.e: 110-01.e1.e1_raw-stretch-age-rebound, 110-01.e1.e2_wide-range-day-rebound; 7.g: no ideas: In falling agitated bars on these coins, no pattern stands out from chance: the lower shadow, the day's fall, the close's location, the stretch's age, volume, volatility, weekday and year were all tried, and the book's gain is the regime's drift concentrated in a few days rather than a graded effect. | 1.50 | 14.0 |
| 110-01.e1.e1_raw-stretch-age-rebound | 110-01.e1_aged-falling-agitated-rebound | plan | no effect (+0.23) | profitable enough | - | 7.c: 110-01.e1.e1.c1_stretch-age-ten-day-rebound, 110-01.e1.e1.c2_stretch-age-next-day-rise, 110-01.e1.e1.c3_short-shadow-beats-long; 7.e: 0 ideas, 2 discoveries (2 explorations) | 1.16 | 13.7 |

## Consumption
7 ideas, 6.22 USD, 81.0 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 0.79 | 4.0 |
| step4_backtest | 0.00 | 62.1 |
| step5_verdict | 1.12 | 3.6 |
| step6_check | 0.00 | 0.2 |
| chart_files | 0.00 | 0.1 |
| step7_7.g | 0.40 | 1.0 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 0.00 | 0.1 |
| step7_7.e | 1.43 | 3.8 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.c | 2.48 | 6.2 |
