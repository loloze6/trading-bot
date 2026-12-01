---
plan: 035-01_falling-agitated-scaled-fall-rebound_1d
idea: 035-01_falling-agitated-scaled-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (788 of 788; 90 % needed).
Evidence:
- Main measure: slope of excess next-day return on forecast (forecast > 0): 0.000327849; t of slope, day-clustered: 1.0149 (threshold: slope t >= 2 confirms (with top-third check); t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean excess next-day return, top third of positive forecasts: 0.00823419, passed: True
- Counts: bars with forecast > 0: 778, distinct days: 471, top-third bars: 260
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation bars are those whose raw scaled_fall value is below 0 (the bar's close-to-close return below 0 when the raw value is not recorded), expected side long; next-day return pairs only within a window and drift is each coin's mean daily return over all its windows; the slope is OLS with intercept and its t uses day-clustered (CR1) standard errors; 'top third' is the positive-forecast bars at or above the 2/3 quantile of the forecast; minimum counts are on bars with forecast > 0 and a valid next-day return, and missing them gives 'not observable' as the workflow states.
- Size: unusual move +0.45 % (t 1.82, the cases of one day together: 327 days) per case over 1 bars, 0.106 of the coin's usual move (4.73 %); normal drift in its direction +0.12 %, total +0.58 %; 508 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.015 (not below 1), 260 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night7_chopreversal_run/plans/035-01_falling-agitated-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night7_chopreversal_run/backtests/035-01_falling-agitated-scaled-fall-rebound_1d`
Measure: `measure.py`
