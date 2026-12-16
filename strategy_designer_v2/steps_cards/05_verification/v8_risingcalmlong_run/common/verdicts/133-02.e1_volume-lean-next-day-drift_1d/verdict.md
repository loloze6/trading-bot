---
plan: 133-02.e1_volume-lean-next-day-drift_1d
idea: 133-02.e1_volume-lean-next-day-drift
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2647 of 2647; 90 % needed).
Evidence:
- Main measure: slope of drift-adjusted next-day return on position held, in-regime coin-days: 0.00232042; slope t, day-clustered: 1.79594 (threshold: confirm if slope t >= 2 (with supporting difference > 0); reject if slope t <= -2)
- Supporting check: mean drift-adjusted next-day return, forecast > 0 minus forecast = 0, in regime: 0.00368635, passed: True
- Counts: distinct days with an in-regime position above 0: 1145, in-regime coin-days in the regression: 5016, distinct days in the regression: 1748
- Decided by: Slope t lies between -2 and 2 (inconclusive rule).
- Reading: Situation bars are those whose 20-day up/down log volume lean (recorded raw value, recomputed inside the window where missing) is above 0 with a positive forecast; the slope t uses an OLS with intercept and day-clustered (CR1) standard errors, so cases of one day are summed; the coin's mean daily return is over all its bars in all windows; the 200-day minimum is counted on distinct UTC days with an in-regime position above 0, and a shortfall gives 'not observable'.
- Size: unusual move +0.29 % (t 1.16, the cases of one day together: 557 days) per case over 1 bars, 0.061 of the coin's usual move (5.19 %); normal drift in its direction +0.15 %, total +0.45 %; 834 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.796 (not below 1), 1145 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-02.e1_volume-lean-next-day-drift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/133-02.e1_volume-lean-next-day-drift_1d`
Measure: `measure.py`
