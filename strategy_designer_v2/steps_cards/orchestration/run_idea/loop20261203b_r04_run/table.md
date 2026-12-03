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
| 039-01.d1_falling-agitated-forced-selling-rebound | 039-01_agitated-swing-fall-low-close-rebound | plan | no effect (+0.93) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 039-01.d1.c1_forced-selling-two-day-rebound | 0.68 | 9.9 |
| 040-01.d1_falling-agitated-fall-rebound | 040-01_agitated-fall-size-next-day-rebound | plan | no effect (+0.61) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 040-01.d1.c1_big-agitated-fall-two-day-rebound, 040-01.d1.c2_swing-scaled-fall-next-day-rebound | 0.69 | 10.1 |
| 042-01.d1_lower-half-close-rebound | 042-01_falling-agitated-low-close-rebound | plan | no effect (-0.51) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 042-01.d1.c1_deep-fall-low-close-rebound, 042-01.d1.c2_wide-day-low-close-rebound | 0.67 | 9.7 |
| 033-01.d2_falling-agitated-fall-rebound | 033-01_scaled-daily-fall-next-day-rebound | plan | inconclusive (+1.12) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 033-01.d2.b1_fall-rebound-all-coins, 033-01.d2.b2_outsized-fall-three-day-rebound | 0.64 | 10.2 |
| 037-02.d2_falling-agitated-sweep-rebound | 037-02_fall-range-beyond-loss-rebound | plan | inconclusive (+1.30) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 037-02.d2.b1_sweep-rebound-more-coins, 037-02.d2.b2_wide-day-fall-rebound | 0.68 | 9.9 |
| 039-02.d2_falling-market-low-close-rebound | 039-02_agitated-high-close-next-day-giveback | plan | no effect (-0.16) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 039-02.d2.c1_wide-day-low-close-rebound, 039-02.d2.c2_big-fall-low-close-rebound | 0.70 | 10.0 |
| 042-01.d2_down-day-low-close-rebound | 042-01_falling-agitated-low-close-rebound | plan | inconclusive (+1.30) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 042-01.d2.b1_graded-fall-low-close-rebound, 042-01.d2.b2_low-close-rebound-more-coins | 0.66 | 9.8 |
| 052-01.d2_falling-agitated-low-close-rebound | 052-01_down-day-low-close-rebound | plan | no effect (-0.90) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 052-01.d2.c1_scaled-fall-next-day-rebound | 0.68 | 9.8 |
| 040-02.d4_falling-agitated-fall-rebound | 040-02_agitated-fall-vs-swing-rebound | plan | no effect (+0.74) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 040-02.d4.c1_agitated-weak-day-rebound, 040-02.d4.c2_agitated-low-close-fall-rebound | 0.70 | 9.6 |
| 032-01.b1_monthly-low-exhaustion-rebound | 032-01_monthly-low-break-cascade | plan | inconclusive (+1.05) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 032-01.b1.b1_monthly-low-rebound-all-coins | 0.66 | 9.4 |
| 032-02.b1_monthly-low-rebound-more-coins | 032-02_monthly-low-exhaustion-rebound | plan | no effect (-0.63) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 032-02.b1.c1_monthly-low-ten-day-rebound, 032-02.b1.c2_range-bottom-ten-day-rise | 0.64 | 10.3 |
| 040-02.b1_falling-agitated-fall-rebound | 040-02_agitated-daily-rise-next-day-giveback | plan | no effect (+0.89) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 040-02.b1.c1_swing-scaled-fall-two-day-rebound, 040-02.b1.c2_three-day-slide-next-day-rebound | 0.69 | 9.4 |
| 041-01.b1_agitated-fall-swing-scaled-bounce | 041-01_agitated-fall-rise-vs-swing-giveback | plan | no effect (+0.88) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 041-01.b1.c1_swing-scaled-fall-two-day-bounce, 041-01.b1.c2_low-close-sharp-fall-bounce | 0.66 | 9.3 |
| 047-01.b1_scaled-fall-rebound-more-coins | 047-01_falling-agitated-scaled-fall-rebound | plan | confirmed (+2.33) | profitable enough | - | - | 0.26 | 23.2 |
| 047-02.b1_falling-agitated-daily-fall-rebound | 047-02_falling-agitated-daily-rise-giveback | plan | no effect (+0.77) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 047-02.b1.c1_sharp-fall-three-day-rebound, 047-02.b1.c2_two-day-fall-rebound | 0.68 | 9.3 |
| 034-01.b2_falling-agitated-fall-rebound | 034-01_agitated-scaled-fall-next-day-rebound | plan | inconclusive (+1.12) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.b: 034-01.b2.b1_falling-agitated-fall-three-day-rebound, 034-01.b2.b2_fall-rebound-more-coins | 0.64 | 9.2 |
| 041-02.b2_agitated-fall-down-day-bounce | 041-02_agitated-fall-rise-vs-range-giveback | plan | no effect (+0.89) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 041-02.b2.c1_agitated-fall-three-day-bounce, 041-02.b2.c2_return-scaled-fall-two-day-bounce; 7.g: 041-02.b2.g1_agitated-fall-three-day-rebound | 1.57 | 10.9 |
| 033-01.d2.d3_agitated-decline-low-close-rebound | 033-01.d2_low-close-rebound-long-side | plan | no effect (+0.08) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 033-01.d2.d3.c1_deep-fall-low-close-rebound, 033-01.d2.d3.c2_sharp-fall-two-day-rebound, 033-01.d2.d3.c3_wide-day-low-close-rebound; 7.g: 033-01.d2.d3.g1_deep-fall-low-close-rebound | 1.32 | 11.2 |
| 077-02_falling-agitated-deep-close-rebound | - | plan | inconclusive (+1.41) | profitable enough | - | 7.b: 077-02.b1_deep-close-rebound-more-coins, 077-02.b2_deep-close-ten-day-rebound; 7.e: 077-02.e1_deep-down-day-close-rebounds, 077-02.e2_sharp-fall-next-day-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.59 | 11.6 |
| 077-02.e1_deep-down-day-close-rebounds | 077-02_falling-agitated-deep-close-rebound | plan | inconclusive (+1.78) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | - | 7.b: 077-02.e1.b1_deep-down-close-rebound-more-coins | 0.95 | 10.0 |
| 077-02.e2_sharp-fall-next-day-rebound | 077-02_falling-agitated-deep-close-rebound | plan | no effect (+0.72) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 077-02.e2.c1_sharp-fall-two-day-rebound, 077-02.e2.c2_two-day-slide-rebound, 077-02.e2.c3_sharp-fall-three-day-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.07 | 10.9 |
| 103-01_aged-falling-agitated-stretch-rise | - | plan | inconclusive (+1.32) | profitable enough | - | 7.b: 103-01.b1_stretch-age-on-more-coins; 7.e: 103-01.e1_aged-agitated-decline-ten-day-rebound; 7.g: no ideas: The explore half holds one coin with 33 grid cases in its falling agitated regime. Age does not grade the rebound there (t 0.44), and none of the other angles stands out from chance, beyond a weak low-close tilt (p 0.08) that the regime map already holds as falling agitated rebound ideas. | 2.63 | 15.7 |
| 103-01.e1_aged-agitated-decline-ten-day-rebound | 103-01_aged-falling-agitated-stretch-rise | missing-components | - | - | - | - | 0.11 | 0.7 |
| 103-02_long-below-mean-decline-rise | - | plan | no effect (-0.77) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | - | 7.c: 103-02.c1_aged-agitated-stretch-rebound, 103-02.c2_old-falling-trend-rebounds, 103-02.c3_aged-stretch-next-day-rebound; 7.g: 0 ideas, 1 discoveries (2 explorations) | 1.03 | 10.0 |
| 105-01_fresh-low-agitated-rebound | - | missing-components | - | - | - | - | 0.06 | 0.3 |
| 105-02_fresh-lowest-close-rebound | - | missing-components | - | - | - | - | 0.06 | 0.2 |
| 103-03_aged-agitation-decline-rise | - | plan | inconclusive (+1.45) | profitable enough | - | 7.b: 103-03.b1_aged-agitation-more-coins, 103-03.b2_stretch-age-ten-day-rebound; 7.e: 103-03.e1_falling-agitated-stretch-age-rebound, 103-03.e2_aged-decline-rebound-agitated; 7.g: no ideas: Across about 15 angles on one coin's 33 regime cases, the strongest pattern, the age of the combined falling-agitated stretch, has t near 1.65 (F3, F4), which does not stand out from chance after this many looks. The brief's own idea, the stretch's age rather than the agitation's age, is the follow-up worth testing on all twelve coins, but these bars do not support it as a finding. | 1.41 | 10.6 |

## Consumption
34 ideas, 27.18 USD, 313.5 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 4.87 | 14.4 |
| step4_backtest | 0.00 | 217.7 |
| step5_verdict | 5.52 | 19.0 |
| step6_check | 0.00 | 1.0 |
| chart_files | 0.00 | 0.4 |
| step7_7.g | 3.40 | 8.7 |
| step7_7.a | 0.00 | 0.3 |
| step7_7.b | 3.73 | 10.7 |
| step7_7.d | 0.00 | 0.3 |
| step7_7.e | 1.94 | 5.2 |
| step7_7.c | 7.71 | 21.6 |
| common_record | 0.00 | 11.5 |
| similarity_check | 0.00 | 0.1 |
| portfolio_update | 0.00 | 2.4 |
