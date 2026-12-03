---
plan: 104-02.d2_range-stretch-ten-day-rise_1d
idea: 104-02.d2_range-stretch-ten-day-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: t of the slope of 10-day excess return (minus coin drift) on forecast, cells of a day clustered: 0.506783; day-clustered OLS t of slope: 0.506783 (threshold: confirm: t >= 2 with supporting check passing; reject: t <= -2; between: inconclusive; at least 100 cells)
- Supporting check: t of 3-day range (forecast) slope with 1-day range added; passes if slope > 0 and t >= 1: 1.50291, passed: True
- Counts: grid cells in the regime: 282, days: 106, cells in supporting regression: 226
- Decided by: The slope's t lies between -2 and 2, the plan's inconclusive rule. No effect (common/verdicts.md): t in the idea's direction +0.507 (below 1), 106 cases (30 needed).
- Reading: The regression has an intercept and day-clustered (sandwich) standard errors; the 3-day range term is the forecast itself; the drift is the coin's mean 10-day return over the 0,10,20,... grid of all its windows; the 1-day range uses std (ddof 1) of the last 20 close-to-close returns within the window; the plan's 'fewer than 100 cells' rule is reported as not observable.
- Size: unusual move -1.37 % (t -1.00, the cases of one day together: 189 days) per case over 10 bars, -0.083 of the coin's usual move (14.55 %); normal drift in its direction +0.93 %, total -0.44 %; 295 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.507 (below 1), 106 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/104-02.d2_range-stretch-ten-day-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/104-02.d2_range-stretch-ten-day-rise_1d`
Measure: `measure.py`
