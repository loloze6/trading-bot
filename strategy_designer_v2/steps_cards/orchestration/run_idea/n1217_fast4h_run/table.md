# Run table (run_idea)

One row per idea run; every status is read from the step's own result file. Each step call: `journal.jsonl`; each helper's output: `logs/`.

| Idea | Parent | Step 3 | Step 5 | Step 6 | Judge | Unseen dates | Step 7: ideas proposed | USD | Minutes |
|---|---|---|---|---|---|---|---|---|---|
| 133-01_upper-sweep-reclaim-reversal | - | plan | no effect (-1.25) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1_heavy-volume-upper-sweep-continues, 133-01.c2_light-volume-upper-sweep-fades, 133-01.c3_rising-market-lower-sweep-continues | 0.78 | 17.9 |
| 133-02_lower-sweep-reclaim-reversal | - | plan | no effect (-1.51) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-02.c1_lower-sweep-reclaim-continues-down, 133-02.c2_heavy-volume-sweep-follow-through, 133-02.c3_rising-market-sweep-continuation | 0.76 | 18.1 |
| 133-03_heavy-volume-upper-sweep-reversal | - | plan | no effect (-2.57) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-03.c1_heavy-volume-upper-sweep-continuation, 133-03.c2_deep-lower-sweep-continuation | 0.74 | 18.1 |
| 133-04_heavy-volume-lower-sweep-reversal | - | plan | no effect (-0.16) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-04.c1_upper-breakout-close-continuation, 133-04.c2_calm-thin-volume-upper-sweep-reversal, 133-04.c3_rising-market-lower-reclaim-fades; 7.g: no ideas: The brief's reversal is absent on both sides, with no grading by depth, close-back distance or volume (F1–F3). Every other pattern found across sweep types, horizons, quantiles, regimes, coins, hours, weekdays and prior-move sizes is either unstable across windows and horizons or no larger than chance after this many looks (F4–F6), so none stands out enough to found an idea. | 1.20 | 20.1 |
| 133-01.c1_heavy-volume-upper-sweep-continues | 133-01_upper-sweep-reclaim-reversal | plan | no effect (+0.44) | not profitable enough (failed: Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.c: 133-01.c1.c1_falling-market-shallow-sweep-fades, 133-01.c1.c2_near-close-upper-sweep-fades; 7.g: 133-01.c1.g1_far-close-above-high-continues, 133-01.c1.g2_heavy-volume-high-break-continues | 1.21 | 20.1 |
| 133-01.c1.g1_far-close-above-high-continues | 133-01.c1_heavy-volume-upper-sweep-continues | plan | inconclusive (+1.25) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues; 7.g: no ideas: The brief's stop-sweep reversal shows no lean back into the range on either side (F2), and the tested breakout continuation is too small for its cost (F1). The one cell that reaches t 2.8, a calm-market fade of a high-side sweep over 24h, is no more than the best of about 100 cells across situations, regimes, depth and volume tertiles, hours, years, coins and windows. It is also graded against the brief's claim (F4) and changes sign in 3 of 10 windows (F5), so it is not a finding I could write an idea on. | 1.30 | 19.6 |
| 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues | 133-01.c1.g1_far-close-above-high-continues | plan | inconclusive (+3.59) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider; 7.g: 0 ideas, 2 discoveries (2 explorations) | 1.08 | 20.9 |
| 133-01.c1.g1.b1.b1_heavy-breakout-continuation-wider | 133-01.c1.g1.b1_heavy-volume-deep-breakout-continues | plan | inconclusive (+3.59) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.g1.b1.b1.b1_rising-market-heavy-breakout-continuation; 7.g: 133-01.c1.g1.b1.b1.g1_calm-heavy-breakdown-continues | 1.20 | 19.9 |
| 133-01.c1.g2_heavy-volume-high-break-continues | 133-01.c1_heavy-volume-upper-sweep-continues | plan | inconclusive (+1.86) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.g2.b1_volume-breakout-more-coins; 7.g: 133-01.c1.g2.g3_pinned-failed-high-break-fades | 1.18 | 20.3 |
| 133-01.c1.g2.b1_volume-breakout-more-coins | 133-01.c1.g2_heavy-volume-high-break-continues | plan | inconclusive (+1.99) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.g2.b1.b1_volume-breakout-full-coin-set, 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation; 7.g: 133-01.c1.g2.b1.g1_deep-heavy-breakout-continues, 133-01.c1.g2.b1.g2_calm-deep-breakdown-continues | 1.15 | 20.8 |
| 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation | 133-01.c1.g2.b1_volume-breakout-more-coins | plan | confirmed (+3.58) | profitable enough | not judged: the run serves no need | - | 7.g: 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation, 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout | 0.99 | 48.8 |
| 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation | 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation | plan | inconclusive (+1.15) | not profitable enough (failed: Sharpe, Sharpe minus holding's Sharpe, Lowest Sharpe, one window left out, Calmar) | not judged: the run serves no need | - | 7.b: 133-01.c1.g2.b1.b2.g1.b1_calm-heavy-breakdown-two-days, 133-01.c1.g2.b1.b2.g1.b2_calm-breakdown-more-coins; 7.g: 133-01.c1.g2.b1.b2.g1.g1_heavy-range-break-continuation, 133-01.c1.g2.b1.b2.g1.g2_heavy-breakdown-short-continuation | 1.19 | 22.3 |
| 133-01.c1.g2.b1.b2.g2_day-session-heavy-breakout | 133-01.c1.g2.b1.b2_heavy-deep-breakout-continuation | plan | confirmed (+3.47) | not profitable enough (failed: Calmar) | not judged: the run serves no need | - | 7.d: 133-01.c1.g2.b1.b2.g2.d1_day-breakout-held-one-day, 133-01.c1.g2.b1.b2.g2.d2_falling-market-day-breakout; 7.g: 133-01.c1.g2.b1.b2.g2.g1_calm-heavy-low-break-continues | 1.53 | 20.4 |
| 136-01_breakout-volume-graded-follow-through | - | plan | confirmed (+6.99) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.d: 136-01.d1_heavy-breakout-long-only, 136-01.d2_rising-market-heavy-breakout-long; 7.g: 136-01.g1_rising-market-heavy-breakout-continuation, 136-01.g2_deep-heavy-breakout-continues, 136-01.g3_downtrend-heavy-breakout-rally | 1.54 | 19.3 |
| 137-01_deep-heavy-breakout-joint-continuation | - | plan | inconclusive (+1.71) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 137-01.b1_deep-heavy-breakout-more-coins, 137-01.b2_extreme-deep-heavy-breakout; 7.g: 137-01.g1_extreme-deep-heavy-breakout-convex | 2.53 | 19.7 |
| 137-01.b1_deep-heavy-breakout-more-coins | 137-01_deep-heavy-breakout-joint-continuation | plan | inconclusive (+1.76) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.b: 137-01.b1.b1_deepest-heaviest-breakouts-continue, 137-01.b1.b2_deep-heavy-breakout-falling-market; 7.g: 137-01.b1.g1_deep-heavy-breakout-two-days, 137-01.b1.g2_falling-market-deep-breakout, 137-01.b1.g3_rising-market-deep-breakout | 1.37 | 16.4 |
| 137-01.b2_extreme-deep-heavy-breakout | 137-01_deep-heavy-breakout-joint-continuation | plan | confirmed (+2.23) | not profitable enough (failed: Sharpe minus holding's Sharpe, Calmar) | not judged: the run serves no need | - | 7.d: 137-01.b2.d1_breakout-after-six-day-rise, 137-01.b2.d2_deep-breakout-held-three-days; 7.g: 137-01.b2.g1_rising-market-deep-heavy-breakout | 2.48 | 17.0 |
| 136-02_heavy-volume-breakout-continuation | - | plan | confirmed (+3.48) | profitable enough | not judged: the run serves no need | - | 7.g: 136-02.g1_light-volume-breakout-fades, 136-02.g2_heavy-breakout-wick-continuation | 0.93 | 41.2 |

## Consumption
18 ideas, 23.15 USD, 400.9 minutes in all.

| Step | USD | Minutes |
|---|---|---|
| step3_plan | 4.39 | 8.5 |
| step4_backtest | 0.00 | 284.3 |
| step5_verdict | 3.60 | 11.7 |
| step6_check | 0.00 | 2.1 |
| chart_files | 0.00 | 1.0 |
| step7_7.g | 7.75 | 18.5 |
| step7_7.a | 0.00 | 0.2 |
| step7_7.b | 3.31 | 8.4 |
| step7_7.e | 0.00 | 0.2 |
| step7_7.d | 1.83 | 4.9 |
| step7_7.c | 2.27 | 5.9 |
| common_record | 0.00 | 46.2 |
| similarity_check | 0.00 | 1.1 |
| portfolio_update | 0.00 | 7.8 |
