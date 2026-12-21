---
plan: 135-02.b2_choppy-agitated-two-day-reversal_1d
idea: 135-02.b2_choppy-agitated-two-day-reversal
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1683 of 1683; 90 % needed).
Evidence:
- Main measure: pooled slope of 10-bar forward return minus coin's mean 10-bar return on the forecast (day-clustered): 0.00312216; day-clustered OLS t of slope: 2.41828 (threshold: confirm: slope > 0 with t >= 2 and both sides reverse; reject: slope t <= -2 or a side's directional mean t <= -2)
- Supporting check: mean outcome < 0 after rises (negative forecast) and > 0 after falls (positive forecast): 0.0181111, passed: True
- Counts: grid cases: 157, cases with negative forecast (after rises): 93, cases with positive forecast (after falls): 64, days: 108
- Decided by: Confirmed: the main slope is positive with t >= 2 and both sides reverse.
- Reading: Grid = positions 0,10,20,... of each window keeping bars in choppy/agitated with non-zero forecast and a 10-bar forward close inside the window; holding = mean of the coin's non-overlapping 10-bar grid returns over all its windows; slope from OLS with intercept, its t and each side's t from deviations summed per UTC day (cluster-robust with G/(G-1)); supporting value is the smaller of the two sides' directional means.
- Size: unusual move +1.74 % (t 1.53, the cases of one day together: 168 days) per case over 10 bars, 0.074 of the coin's usual move (16.61 %); normal drift in its direction +0.07 %, total +1.81 %; 215 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (45 cases, 69 days)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/135-02.b2_choppy-agitated-two-day-reversal_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/135-02.b2_choppy-agitated-two-day-reversal_1d`
Measure: `measure.py`
