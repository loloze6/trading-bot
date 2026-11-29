---
plan: 038-01_rising-market-scaled-rally-continuation_1d
idea: 038-01_rising-market-scaled-rally-continuation
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of excess 3-bar forward return on forecast (rising-profile grid bars): 0.000830674; OLS t of slope: 3.97988 (threshold: confirm: slope > 0 with t >= 2 and mean unusual move > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean unusual move (strength) of long cases: 0.0537419, passed: True
- Counts: grid cases with forecast > 0: 3683, grid cases in rising profile: 6475, supporting check cases: 4049
- Decided by: The slope is positive with t >= 2 and the mean unusual move of the forecast > 0 cases is above 0.
- Reading: Rising profile read as regime not 'chop'; excess return uses the coin's mean 3-bar return on the non-overlapping grid of all its windows; supporting-check cases are the workflow's long bets (forecast rise >= 2 points from its lowest level since the last bet), one per 3-bar grid cell, strength = (return - drift) / the coin's 3-bar std; the plan's 'fewer than 100 is inconclusive' minimum is reported as 'not observable' per the workflow.
- Size: unusual move +0.54 % (t 1.82, the cases of one day together: 1453 days) per case over 3 bars, 0.054 of the coin's usual move (9.27 %); normal drift in its direction +0.47 %, total +1.01 %; 4049 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night7_panic_run/plans/038-01_rising-market-scaled-rally-continuation_1d.md`
Record: `steps_cards/04_backtest/night7_panic_run/common/backtests/038-01_rising-market-scaled-rally-continuation_1d`
Measure: `measure.py`
