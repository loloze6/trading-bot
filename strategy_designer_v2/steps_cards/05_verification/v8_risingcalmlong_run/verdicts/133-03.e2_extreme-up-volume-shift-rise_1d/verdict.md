---
plan: 133-03.e2_extreme-up-volume-shift-rise_1d
idea: 133-03.e2_extreme-up-volume-shift-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1464 of 1464; 90 % needed).
Evidence:
- Main measure: mean excess 5-bar return of top-fifth forecast cases in rising calm regime: 0.00642715; day-clustered t of the mean: 0.277115 (threshold: confirm t >= 2 with supporting difference > 0; reject t <= -2; at least 30 top-fifth days)
- Supporting check: top-fifth minus other cases mean excess 5-bar return: 0.000390632, passed: True
- Counts: top-fifth cases (independent days): 49, top-fifth cases: 73, other cases: 543
- Decided by: The top-fifth mean excess return has a t between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.277 (below 1), 49 cases (30 needed).
- Reading: Situation check: a bar is of the plan's situation, on its side, when the recorded raw UpDayVolumeShareComponent change is > 0 and the forecast is > 0. An active bar with no recorded raw value counts as not agreeing. Criterion: 'all windows' drift is the coin's mean 5-bar return on the non-overlapping grid of all its windows. 'Top fifth' is forecast >= the 80th percentile of the positive forecasts on the grid, rising-calm bars with a 5-bar return, all coins pooled, with ties at the cut counted in. 'Other cases' are the grid rising-calm bars with forecast >= 0 and below that cut. The t is the day-clustered t: each day's deviations from the mean are summed, with a D/(D-1) small-sample factor. Minimum count: fewer than 30 independent top-fifth days gives 'not observable'.
- Size: unusual move +1.75 % (t 1.95, the cases of one day together: 223 days) per case over 5 bars, 0.133 of the coin's usual move (11.88 %); normal drift in its direction +0.93 %, total +2.68 %; 285 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.277 (below 1), 49 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03.e2_extreme-up-volume-shift-rise_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03.e2_extreme-up-volume-shift-rise_1d`
Measure: `measure.py`
