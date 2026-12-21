---
plan: 137-01_choppy-fall-convex-rebound_1d
idea: 137-01_choppy-fall-convex-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3407 of 3407; 90 % needed).
Evidence:
- Main measure: t of the x² coefficient (excess next-day return on x and x², clustered by day): 0.433542; day-clustered t of x² coefficient: 0.433542 (threshold: x² coefficient positive with t >= 2 (confirm), negative with t <= -2 (reject))
- Supporting check: mean position x excess next-day return on choppy bars > 0 with t >= 2: 0.000605229, passed: True
- Counts: down-day cases: 3377, cases with x >= 2: 203
- Decided by: The x² coefficient's t = 0.43 lies between -2 and 2 and no reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.434 (below 1), 203 cases (30 needed).
- Reading: Cases are all recorded bars with a negative scaled_fall raw value and a next-day return in the same window, with no regime filter since the main measure names none, while the supporting check uses the bars whose regime_trend is choppy; the deep-fall t is the ordinary t of the mean; a reject rule met takes precedence over the confirm rule; the plan's 'fewer is inconclusive' minimum is reported as not observable.
- Size: unusual move +0.27 % (t 1.24, the cases of one day together: 892 days) per case over 1 bars, 0.055 of the coin's usual move (5.34 %); normal drift in its direction +0.16 %, total +0.43 %; 1590 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.434 (below 1), 203 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/137-01_choppy-fall-convex-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/137-01_choppy-fall-convex-rebound_1d`
Measure: `measure.py`
