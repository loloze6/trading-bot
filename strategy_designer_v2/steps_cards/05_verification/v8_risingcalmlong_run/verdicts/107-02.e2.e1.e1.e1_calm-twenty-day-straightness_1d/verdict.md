---
plan: 107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d
idea: 107-02.e2.e1.e1.e1_calm-twenty-day-straightness
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1982 of 1982; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of 5-day excess return on forecast (grid bars, forecast > 0): 0.00233883; OLS slope t: 2.07854 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: independent grid cases with a forecast above 0: 385
- Decided by: The slope is positive with t >= 2: excess 5-day returns grow with the straightness of the climb.
- Reading: The situation is a positive 20-day close-to-close return inside the window (with a positive raw efficiency ratio when recorded) on the long side, active bars whose 20-day return cannot be computed inside their window are left out of the agreement; the coin's mean 5-day return is taken over the non-overlapping 5-bar grid of all its windows, the slope is ordinary least squares of excess return on the forecast with its usual t, and the 100-case minimum is applied as a 'not observable' gate.
- Size: unusual move +1.15 % (t 1.35, the cases of one day together: 251 days) per case over 5 bars, 0.087 of the coin's usual move (11.88 %); normal drift in its direction +0.94 %, total +2.09 %; 356 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.00149 on the check half (2022 onward) against +0.002339 on every window
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-02.e2.e1.e1.e1_calm-twenty-day-straightness_1d`
Measure: `measure.py`
