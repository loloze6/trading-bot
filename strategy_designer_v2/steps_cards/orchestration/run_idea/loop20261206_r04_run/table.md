# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|
| 102-01_days-since-new-low-rise | - | plan | no effect (-1.93) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 102-01.c1_fresh-low-bounces-short, 102-01.c2_fresh-low-weekly-rebound | 0.71 | 13.2 |
| 110-01_lower-shadow-rebound-graded | - | plan | no effect (-0.45) | profitable enough | - | 7.c: 110-01.c1_sharp-fall-next-day-rebound, 110-01.c2_close-at-low-short-rebound; 7.e: 110-01.e1_aged-falling-agitated-rebound | 1.27 | 13.9 |
| 102-02_days-since-lowest-close-rise | - | plan | no effect (-0.00) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 102-02.c1_fresh-closing-low-rebound, 102-02.c2_fresh-low-five-day-rebound | 0.80 | 12.9 |
| 110-02_close-recovery-off-low | - | plan | no effect (-1.20) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 110-02.c1_weak-close-next-day-rebound, 110-02.c2_down-day-one-day-reversal | 0.67 | 12.7 |
| 110-01.e1_aged-falling-agitated-rebound | 110-01_lower-shadow-rebound-graded | plan | no effect (+0.13) | profitable enough | - | 7.c: 110-01.e1.c1_aged-falling-agitated-uncapped, 110-01.e1.c2_aged-stretch-next-day-rebound; 7.e: 110-01.e1.e1_raw-stretch-age-rebound, 110-01.e1.e2_wide-range-day-rebound; 7.g: no ideas: In falling agitated bars on these coins, no pattern stands out from chance: the lower shadow, the day's fall, the close's location, the stretch's age, volume, volatility, weekday and year were all tried, and the book's gain is the regime's drift concentrated in a few days rather than a graded effect. | 1.50 | 14.0 |
| 110-01.e1.e1_raw-stretch-age-rebound | 110-01.e1_aged-falling-agitated-rebound | plan | no effect (+0.23) | profitable enough | - | 7.c: 110-01.e1.e1.c1_stretch-age-ten-day-rebound, 110-01.e1.e1.c2_stretch-age-next-day-rise, 110-01.e1.e1.c3_short-shadow-beats-long; 7.e: 0 ideas, 2 discoveries (2 explorations) | 1.16 | 13.7 |
| 110-01.e1.e2_wide-range-day-rebound | 110-01.e1_aged-falling-agitated-rebound | plan | no effect (+0.75) | not profitable enough (failed: Calmar) | - | 7.c: 110-01.e1.e2.c1_close-at-low-next-day-rebound; 7.g: no ideas: Across about 50 angles in falling agitated markets (shadow, range, close location, recent returns, distance to the 20-day extremes, volume, volatility, weekday, coin), no pattern stands out from chance beyond the regime's own upward drift, and that drift is already held by the four falling agitated long strategies on the map. | 1.10 | 14.1 |
| 037-02.d2.b1_sweep-rebound-more-coins | 037-02.d2_falling-agitated-sweep-rebound | plan | inconclusive (+1.48) | profitable enough | - | 7.b: 037-02.d2.b1.b1_sweep-rebound-over-three-days; 7.e: 037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound; 7.g: 037-02.d2.b1.g1_sweep-rebound-three-days | 4.71 | 28.0 |
| 037-02.d2.b1.e1_wide-against-recent-deep-fall-rebound | 037-02.d2.b1_sweep-rebound-more-coins | plan | no effect (+0.11) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.c: 037-02.d2.b1.e1.c1_wide-deep-fall-three-day-rebound, 037-02.d2.b1.e1.c2_wide-down-day-three-day-rebound | 0.70 | 13.1 |
| 107-02_climax-volume-quick-normalisation | - | plan | no effect (+0.39) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 107-02.c1_held-climax-heavy-volume, 107-02.c2_up-close-climax-absorption; 7.g: 107-02.g1_climax-size-graded-rebound, 107-02.g2_climax-size-ten-day-rebound | 2.46 | 15.2 |
| 042-01.d2.b1_graded-fall-low-close-rebound | 042-01.d2_down-day-low-close-rebound | plan | inconclusive (+1.03) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 042-01.d2.b1.b1_graded-fall-three-day-rebound, 042-01.d2.b1.b2_graded-fall-rebound-more-coins; 7.g: 042-01.d2.b1.g1_deep-fall-two-day-rebound, 042-01.d2.b1.g2_fall-depth-low-close-rebound | 1.15 | 14.0 |
| 054-01.b1.b1_weak-close-reclaim-rebounds | 054-01.b1_reclaimed-low-all-coins | plan | no effect (+0.74) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 054-01.b1.b1.c1_strong-close-reclaim-rebounds; 7.g: no ideas: Inside falling agitated long, the explore half shows only 4 reclaimed pierces and no pattern that stands out once the many angles tried are counted. The angles were close location, depth under the low, 1/5/20-day returns, range, volatility and its ratio, volume surges, distance to the 30-day high and low, weekday, coin and year. The best candidate (5-day volume surge, t about 1.2) is not distinguishable from chance, and the regime's own drift is already held by the map's falling agitated long books. | 1.09 | 13.9 |
| 054-02.b1.b1_reclaim-rebound-after-deep-fall | 054-02.b1_reclaim-rebound-all-coins | plan | no effect (+0.98) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 054-02.b1.b1.c1_reclaim-rebound-after-shallow-fall; 7.g: 054-02.b1.b1.g1_reclaim-rebound-after-shallow-fall, 054-02.b1.b1.g2_falling-agitated-shallow-decline-strength | 1.16 | 14.3 |

## Consumption
13 ideas, 18.48 USD, 193.1 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 2.58 | 7.2 |
| step4_backtest | 0.00 | 138.1 |
| step5_verdict | 2.48 | 7.9 |
| step6_check | 0.00 | 0.4 |
| chart_files | 0.00 | 0.2 |
| step7_7.g | 2.95 | 7.3 |
| step7_7.a | 0.00 | 0.1 |
| step7_7.b | 4.07 | 15.4 |
| step7_7.e | 1.82 | 4.9 |
| step7_7.d | 0.00 | 0.1 |
| step7_7.c | 4.58 | 11.5 |
