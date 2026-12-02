---
plan: 047-01_falling-agitated-scaled-fall-rebound_1d
idea: 047-01_falling-agitated-scaled-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: mean unusual 3-day move after cases (forecast > 0), per-day clustered t: 0.00630625; t of the mean, same-day cases summed: 1.1159 (threshold: confirm: mean > 0 with t >= 2 over >= 30 case-days and slope > 0; reject: mean < 0 with t <= -2 over >= 30 case-days)
- Supporting check: least-squares slope of unusual move on forecast (> 0): 0.00123081, passed: True
- Counts: case-days: 233, cases: 634
- Decided by: t is between -2 and 2 (or not computable) over at least 30 case-days: inconclusive.
- Reading: Down day read as the recorded raw scaled return < 0 (close below the previous close in the window where not recorded), side long = forecast > 0; cases are grid bars (positions 0,3,6,... per window) with forecast > 0 and a close 3 bars later in the same window; drift is the coin's mean 3-bar return on the same grid over all its windows; t uses the deviations from the mean summed per UTC day (cluster-robust standard error), and case-days count distinct UTC dates of cases.
- Size: unusual move +0.41 % (t 0.95, the cases of one day together: 446 days) per case over 3 bars, 0.051 of the coin's usual move (8.33 %); normal drift in its direction +0.26 %, total +0.67 %; 1064 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.116 (not below 1), 233 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_panic_run/plans/047-01_falling-agitated-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_panic_run/common/backtests/047-01_falling-agitated-scaled-fall-rebound_1d`
Measure: `measure.py`
