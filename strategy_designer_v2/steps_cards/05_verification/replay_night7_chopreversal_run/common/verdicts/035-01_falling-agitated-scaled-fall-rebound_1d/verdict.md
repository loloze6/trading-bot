---
plan: 035-01_falling-agitated-scaled-fall-rebound_1d
idea: 035-01_falling-agitated-scaled-fall-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: slope of excess next-day return on forecast (forecast > 0): 0.000189563; t of slope, day-clustered: 0.685653 (threshold: slope t >= 2 confirms (with top-third check); t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess next-day return, top third of positive forecasts: 0.00302986, passed: True
- Counts: bars with forecast > 0: 2080, distinct days: 727, top-third bars: 694
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.686 (below 1), 694 cases (30 needed).
- Reading: Situation bars are those whose raw scaled_fall value is below 0 (the bar's close-to-close return below 0 when the raw value is not recorded), expected side long; next-day return pairs only within a window and drift is each coin's mean daily return over all its windows; the slope is OLS with intercept and its t uses day-clustered (CR1) standard errors; 'top third' is the positive-forecast bars at or above the 2/3 quantile of the forecast; minimum counts are on bars with forecast > 0 and a valid next-day return, and missing them gives 'not observable' as the workflow states.
- Size: unusual move +0.15 % (t 0.59, the cases of one day together: 535 days) per case over 1 bars, 0.032 of the coin's usual move (4.82 %); normal drift in its direction +0.08 %, total +0.22 %; 1369 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.686 (below 1), 694 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_chopreversal_run/plans/035-01_falling-agitated-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/common/backtests/035-01_falling-agitated-scaled-fall-rebound_1d`
Measure: `measure.py`
