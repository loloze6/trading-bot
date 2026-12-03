---
plan: 039-01.b1_choppy-calm-swing-continuation_1d
idea: 039-01.b1_choppy-calm-swing-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2781 of 2781; 90 % needed).
Evidence:
- Main measure: slope of the 5-day excess return on the forecast, all coins pooled: 0.000613604; t with errors clustered by day: 1.33218 (threshold: confirm: slope > 0 with day-clustered t >= 2 and supporting check passing; reject: slope < 0 with t <= -2)
- Supporting check: mean directional excess return, large |forecast| half minus small half: 0.0202433, passed: True
- Counts: independent cases: 537, distinct days: 257
- Decided by: The slope's |t| is below 2 (or undefined), which the plan calls inconclusive.
- Reading: Cases are grid bars 0,5,10,... of each window with a full 5-bar forward return in the window; the coin's mean 5-day return uses all its grid bars over all windows; the slope is OLS with an intercept and its t uses a day-clustered sandwich error with the G/(G-1) small-sample factor; the large half is |forecast| > median and the small half |forecast| <= median; the plan's 'fewer than 50 cases or 30 days' rule is applied as 'not observable' per the workflow.
- Size: unusual move -0.18 % (t -0.34, the cases of one day together: 358 days) per case over 5 bars, -0.017 of the coin's usual move (11.34 %); normal drift in its direction +0.03 %, total -0.15 %; 493 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.332 (not below 1), 537 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/039-01.b1_choppy-calm-swing-continuation_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/039-01.b1_choppy-calm-swing-continuation_1d`
Measure: `measure.py`
