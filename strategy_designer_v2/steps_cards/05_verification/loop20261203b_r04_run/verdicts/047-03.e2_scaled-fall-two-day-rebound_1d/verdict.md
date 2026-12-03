---
plan: 047-03.e2_scaled-fall-two-day-rebound_1d
idea: 047-03.e2_scaled-fall-two-day-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: t of slope of excess 2-bar return on forecast (in-regime grid bars): 0.0893155; OLS slope t, day-clustered: 0.0893155 (threshold: confirm: t >= 2 with forecast-weighted mean excess > 0; reject: t <= -2)
- Supporting check: forecast-weighted mean excess 2-bar return (forecast > 0): 0.00157639, passed: True
- Counts: grid cases with forecast > 0: 574, days of those cases: 274, in-regime grid bars: 1197
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.089 (below 1), 274 cases (30 needed).
- Reading: The coin's mean 2-bar return is taken over all its grid bars in all windows (any regime), the regression uses every in-regime grid bar including forecast 0, and 'cases summed per day' is read as a day-clustered sandwich standard error (each day's x-deviation-times-residual products summed, no small-sample correction); the plan's minimum of 30 cases, when not met, gives 'not observable'.
- Size: unusual move +0.15 % (t 0.46, the cases of one day together: 392 days) per case over 2 bars, 0.023 of the coin's usual move (6.76 %); normal drift in its direction +0.21 %, total +0.35 %; 718 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.089 (below 1), 274 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/047-03.e2_scaled-fall-two-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/047-03.e2_scaled-fall-two-day-rebound_1d`
Measure: `measure.py`
