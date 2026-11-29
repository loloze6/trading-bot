---
plan: 035-02_swing-wide-low-close-rebounds_1d
idea: 035-02_swing-wide-low-close-rebounds
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day excess return on forecast (all coins, windows): 0.000318219; OLS t, day-clustered: 3.00582 (threshold: confirm: slope > 0 with t >= 2 and top-minus-bottom fifth > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean next-day excess return, top fifth minus bottom fifth of forecasts (per coin): 0.00568869, passed: True
- Counts: independent days: 3864, bars with forecast >= 2: 48154, bars: 55178
- Decided by: The slope is positive with t >= 2 and the top-minus-bottom fifth difference is above 0.
- Reading: Every recorded bar enters the regression (forecast 0 included), the coin mean is over all its next-day returns in all windows, t is OLS with day-clustered errors, the fifths are cut per coin by forecast rank (ties broken by time order), and a minimum count not reached is reported as 'not observable'.
- Size: unusual move +0.07 % (t 0.67, the cases of one day together: 3140 days) per case over 1 bars, 0.012 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +0.21 %; 22475 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night7_steadydecline_run/plans/035-02_swing-wide-low-close-rebounds_1d.md`
Record: `steps_cards/04_backtest/night7_steadydecline_run/common/backtests/035-02_swing-wide-low-close-rebounds_1d`
Measure: `measure.py`
