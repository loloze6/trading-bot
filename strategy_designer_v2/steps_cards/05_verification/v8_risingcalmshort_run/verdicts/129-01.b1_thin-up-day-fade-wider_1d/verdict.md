---
plan: 129-01.b1_thin-up-day-fade-wider_1d
idea: 129-01.b1_thin-up-day-fade-wider
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (932 of 932; 90 % needed).
Evidence:
- Main measure: mean drift-adjusted short 5-bar return per case (before costs): 0.00751168; t of the mean, cases summed per day: 1.65436 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of drift-adjusted short return on |forecast|, t >= 1 and slope > 0: 1.35029, passed: True
- Counts: cases: 441, distinct days: 299
- Decided by: The main t lies between -2 and 2, which the plan calls inconclusive.
- Reading: The situation is rebuilt as an up close (close above the window's prior close) with the recorded lightness raw value (log volume over the prior 30-bar mean) below 0, recomputed from volumes where not recorded, active bars whose situation cannot be evaluated (no prior bar in the window) left out; a case is a short bet (forecast rising on the short side by at least 2 points from its lowest level since the last bet), the first one per 5-bar grid cell of each window, needing a close 5 bars later in the same window; the drift is the coin's mean 5-bar return on the non-overlapping grid of all its windows; the main t uses day-clustered standard errors (deviations summed per UTC day, with a D/(D-1) correction); the supporting check is an OLS slope t.
- Size: unusual move +0.75 % (t 1.66, the cases of one day together: 299 days) per case over 5 bars, 0.071 of the coin's usual move (11.92 %); normal drift in its direction -0.71 %, total +0.04 %; 441 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.654 (not below 1), 441 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/129-01.b1_thin-up-day-fade-wider_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/129-01.b1_thin-up-day-fade-wider_1d`
Measure: `measure.py`
