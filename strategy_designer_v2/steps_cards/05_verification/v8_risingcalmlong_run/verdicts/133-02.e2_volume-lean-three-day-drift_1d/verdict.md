---
plan: 133-02.e2_volume-lean-three-day-drift_1d
idea: 133-02.e2_volume-lean-three-day-drift
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1703 of 1703; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-day forward return minus coin's mean 3-day return on the recorded forecast, rising calm grid coin-days: 0.000795467; OLS slope t: 1.87624 (threshold: confirm: slope > 0 with t >= 2.0 (and supporting check passes); reject: slope < 0 with t <= -2.0)
- Supporting check: forecast slope with controls 20-day return and 20-day up-day count: positive with t >= 1.5: 0.975651, passed: False
- Counts: grid coin-days in rising calm: 1037, grid coin-days in rising calm with forecast above 0: 556, grid coin-days in controlled regression: 851
- Decided by: Inconclusive rule: the main t lies between -2.0 and 2.0.
- Reading: Grid coin-days are the bars at positions 0,3,6,... of each window in rising calm with a 3-bar forward return inside the window (counted for the minimums too), the coin's mean is over that grid on all its windows, the regressions are OLS with an intercept, the controls use close[t]/close[t-20]-1 and the count of up closes among the last 20 day-to-day changes (rows lacking 20 prior bars left out of the controlled regression), and a minimum not reached gives 'not observable'.
- Size: unusual move +1.58 % (t 2.73, the cases of one day together: 318 days) per case over 3 bars, 0.186 of the coin's usual move (8.91 %); normal drift in its direction +0.55 %, total +2.13 %; 406 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.876 (not below 1), 556 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-02.e2_volume-lean-three-day-drift_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-02.e2_volume-lean-three-day-drift_1d`
Measure: `measure.py`
