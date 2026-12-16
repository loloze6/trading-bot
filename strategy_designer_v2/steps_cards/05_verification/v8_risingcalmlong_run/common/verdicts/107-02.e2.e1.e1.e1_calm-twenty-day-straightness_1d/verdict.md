---
plan: 107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d
idea: 107-02.e2.e1.e1.e1_calm-twenty-day-straightness
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3092 of 3092; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of 5-day excess return on forecast (grid bars, forecast > 0): 0.0014695; OLS slope t: 1.82532 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: independent grid cases with a forecast above 0: 598
- Decided by: The t lies between -2 and 2, which neither confirms nor rejects.
- Reading: The situation is a positive 20-day close-to-close return inside the window (with a positive raw efficiency ratio when recorded) on the long side, active bars whose 20-day return cannot be computed inside their window are left out of the agreement; the coin's mean 5-day return is taken over the non-overlapping 5-bar grid of all its windows, the slope is ordinary least squares of excess return on the forecast with its usual t, and the 100-case minimum is applied as a 'not observable' gate.
- Size: unusual move +0.10 % (t 0.16, the cases of one day together: 359 days) per case over 5 bars, -0.001 of the coin's usual move (11.90 %); normal drift in its direction +0.80 %, total +0.90 %; 567 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.825 (not below 1), 598 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/common/backtests/107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d`
Measure: `measure.py`
