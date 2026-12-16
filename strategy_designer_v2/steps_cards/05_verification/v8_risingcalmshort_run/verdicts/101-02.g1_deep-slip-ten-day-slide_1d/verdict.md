---
plan: 101-02.g1_deep-slip-ten-day-slide_1d
idea: 101-02.g1_deep-slip-ten-day-slide
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2479 of 2479; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return (minus coin drift) on forecast: 0.00265218; t with day-clustered standard errors: 1.79217 (threshold: confirm: slope > 0 with clustered t >= 2 (and supporting check > 0); reject: slope < 0 with t <= -2)
- Supporting check: mean of position x (10-bar forward return minus drift), before costs: 0.0053497, passed: True
- Counts: independent cases: 235, distinct days: 116
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Cases are grid bars (positions 0,10,20,... of each window, with t+10 inside the window) whose recorded regime is rising and calm and whose forecast is nonzero, drift is the coin's mean 10-bar grid return over all its windows, the regression has an intercept with CR1 day-clustered errors, the position is postRebalance_current_allocation at the case bar, and the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow.
- Size: unusual move -1.03 % (t -0.84, the cases of one day together: 200 days) per case over 10 bars, -0.060 of the coin's usual move (16.48 %); normal drift in its direction -1.34 %, total -2.36 %; 265 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.792 (not below 1), 235 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/101-02.g1_deep-slip-ten-day-slide_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/101-02.g1_deep-slip-ten-day-slide_1d`
Measure: `measure.py`
