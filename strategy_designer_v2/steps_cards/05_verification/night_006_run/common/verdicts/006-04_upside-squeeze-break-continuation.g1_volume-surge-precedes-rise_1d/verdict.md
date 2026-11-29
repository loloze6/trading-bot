---
plan: 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d
idea: 006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: t of slope of pooled coin-excess 3-bar return on forecast: 0.000448711; OLS slope t: 3.72873 (threshold: confirm if t >= 2 with forecast-weighted mean excess > 0; reject if t <= -2; at least 300 grid cases with forecast > 0)
- Supporting check: forecast-weighted mean excess 3-bar return > 0: 0.00436337, passed: True
- Counts: grid cases with forecast > 0: 7618, grid cases: 18160
- Decided by: The slope's t is 2 or more, the forecast-weighted mean excess return is above 0, with at least 300 grid cases where forecast > 0.
- Reading: The grid is positions 0, 3, 6, ... of each window, keeping only cases with a full 3-bar forward return inside the window. The coin's mean 3-bar return is taken over all its grid cases across windows. The slope's t is from ordinary least squares on all pooled grid cases, zero forecasts included. Fewer than 300 forecast > 0 cases is reported as 'not observable', following the workflow's rule for minimum counts rather than the plan's 'inconclusive'.
- Size: unusual move +0.71 % (t 2.66, the cases of one day together: 1859 days) per case over 3 bars, 0.068 of the coin's usual move (9.27 %); normal drift in its direction +0.42 %, total +1.13 %; 5158 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night_006_run/plans/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d.md`
Record: `steps_cards/04_backtest/night_006_run/common/backtests/006-04_upside-squeeze-break-continuation.g1_volume-surge-precedes-rise_1d`
Measure: `measure.py`
