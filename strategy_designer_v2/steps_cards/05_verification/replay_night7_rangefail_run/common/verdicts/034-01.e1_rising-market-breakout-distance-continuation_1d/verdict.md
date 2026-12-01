---
plan: 034-01.e1_rising-market-breakout-distance-continuation_1d
idea: 034-01.e1_rising-market-breakout-distance-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (2080 of 2080; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean 3-bar excess return (over coin's normal 3-bar drift) on forecast>0 grid bars: 0.0278948; t of the forecast-weighted mean, same-day cases pooled: 3.14141 (threshold: confirm: mean > 0 with t >= 2 (same-day cases pooled) and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of 3-bar excess return on forecast: 0.00248076, passed: True
- Counts: cases: 684, cases on distinct days: 339
- Decided by: The forecast-weighted mean excess return is above 0 with t >= 2 and the slope on the forecast is positive.
- Reading: Situation = raw dist_above_high (last_history_value, or the price-recomputed close minus prior 20-bar closing high inside the window when unrecorded) > 0 with forecast > 0; cases are grid bars (positions 0,3,6,... of each window) with forecast > 0 and a 3-bar forward return inside the window, the drift is the coin's mean over the same grid across all its windows, the weighted t sums the weighted deviations per UTC day with a K/(K-1) correction, and 'cases on distinct days' is the number of distinct UTC days among the cases.
- Size: unusual move +2.05 % (t 4.08, the cases of one day together: 562 days) per case over 3 bars, 0.242 of the coin's usual move (8.81 %); normal drift in its direction +0.45 %, total +2.50 %; 892 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/replay_night7_rangefail_run/plans/034-01.e1_rising-market-breakout-distance-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night7_rangefail_run/common/backtests/034-01.e1_rising-market-breakout-distance-continuation_1d`
Measure: `measure.py`
