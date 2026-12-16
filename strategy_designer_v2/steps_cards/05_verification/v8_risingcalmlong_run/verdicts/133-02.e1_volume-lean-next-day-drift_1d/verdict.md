---
plan: 133-02.e1_volume-lean-next-day-drift_1d
idea: 133-02.e1_volume-lean-next-day-drift
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1703 of 1703; 90 % needed).
Evidence:
- Main measure: slope of drift-adjusted next-day return on position held, in-regime coin-days: 0.00344286; slope t, day-clustered: 2.04815 (threshold: confirm if slope t >= 2 (with supporting difference > 0); reject if slope t <= -2)
- Supporting check: mean drift-adjusted next-day return, forecast > 0 minus forecast = 0, in regime: 0.00576206, passed: True
- Counts: distinct days with an in-regime position above 0: 928, in-regime coin-days in the regression: 3170, distinct days in the regression: 1397
- Decided by: Slope t >= 2 and the supporting difference is greater than 0 (confirm rule).
- Reading: Situation bars are those whose 20-day up/down log volume lean (recorded raw value, recomputed inside the window where missing) is above 0 with a positive forecast; the slope t uses an OLS with intercept and day-clustered (CR1) standard errors, so cases of one day are summed; the coin's mean daily return is over all its bars in all windows; the 200-day minimum is counted on distinct UTC days with an in-regime position above 0, and a shortfall gives 'not observable'.
- Size: unusual move +0.70 % (t 2.09, the cases of one day together: 403 days) per case over 1 bars, 0.140 of the coin's usual move (5.32 %); normal drift in its direction +0.18 %, total +0.88 %; 530 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.001487 on the check half (2022 onward) against +0.003443 on every window
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-02.e1_volume-lean-next-day-drift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-02.e1_volume-lean-next-day-drift_1d`
Measure: `measure.py`
