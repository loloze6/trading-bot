---
plan: 060-01.g1.d2_wide-day-close-location-graded-fade_1d
idea: 060-01.g1.d2_wide-day-close-location-graded-fade
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean next-day excess fall (short-signed return minus coin mean daily return) on case bars: 0.00655672; t of the mean, cases of one day taken together: 1.67731 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess fall on abs(forecast): 0.00120328, passed: True
- Counts: distinct case days: 383, case bars: 996
- Decided by: t between -2 and 2: the inconclusive rule.
- Reading: Cases are every bar with forecast < 0 (1-bar horizon, so every bar is on the grid), the drift is the coin's mean 1-bar return over all its windows, the day-grouped t sums the deviations per UTC day, the slope is an ordinary least-squares slope required only to be > 0, and the 30-day minimum maps to 'not observable'.
- Size: unusual move +0.67 % (t 1.66, the cases of one day together: 336 days) per case over 1 bars, 0.143 of the coin's usual move (4.79 %); normal drift in its direction -0.09 %, total +0.58 %; 869 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.677 (not below 1), 383 cases (30 needed)
Plan: `steps_cards/03_test_plan/night8_risingagitated_run/plans/060-01.g1.d2_wide-day-close-location-graded-fade_1d.md`
Record: `steps_cards/04_backtest/night8_risingagitated_run/common/backtests/060-01.g1.d2_wide-day-close-location-graded-fade_1d`
Measure: `measure.py`
