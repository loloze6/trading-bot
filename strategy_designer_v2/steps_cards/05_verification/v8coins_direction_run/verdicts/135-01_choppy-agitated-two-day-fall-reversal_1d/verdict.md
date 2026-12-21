---
plan: 135-01_choppy-agitated-two-day-fall-reversal_1d
idea: 135-01_choppy-agitated-two-day-fall-reversal
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (857 of 857; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 10-day return (over holding): 0.0427266; t of the weighted mean, cases of a day summed: 1.4468 (threshold: confirm: t >= 2 with slope > 0; reject: t <= -2; otherwise inconclusive)
- Supporting check: least-squares slope of excess 10-day return on forecast > 0: 0.00596757, passed: True
- Counts: cases: 64, distinct days: 49
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are grid bars (positions 0,10,20,... of each window) with forecast > 0 and a close 10 bars later in the same window; holding is the coin's mean 10-day return on the same grid over all its windows; the t uses per-day sums of forecast-weighted deviations from the weighted mean (clustered by day); the plan's 'fewer than 30 cases or 20 days' minimums give 'not observable'.
- Size: unusual move +0.56 % (t 0.44, the cases of one day together: 150 days) per case over 10 bars, 0.028 of the coin's usual move (16.61 %); normal drift in its direction +0.96 %, total +1.52 %; 182 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.447 (not below 1), 64 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/135-01_choppy-agitated-two-day-fall-reversal_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/135-01_choppy-agitated-two-day-fall-reversal_1d`
Measure: `measure.py`
