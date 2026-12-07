---
plan: 103-01.b2_wide-range-day-3-day-rise_1d
idea: 103-01.b2_wide-range-day-3-day-rise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1568 of 1568; 90 % needed).
Evidence:
- Main measure: OLS slope t of in-regime excess 3-bar return on forecast (non-overlapping grid): 0.000629216; OLS slope t: 1.52221 (threshold: confirm if t >= 2 and the wide-down-day check passes; reject if t <= -2; else inconclusive)
- Supporting check: mean excess 3-bar return of grid cases with forecast > 0 and close below prior close (> 0): -0.000577283, passed: False
- Counts: in-regime grid cases: 1373, in-regime grid cases with forecast > 0: 509, wide down day cases: 247
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation read as raw range multiple > 0 (day wider than its 20-day mean range) on the long side, raw value recomputed from prices where not recorded; the coin's mean 3-bar return is the mean over every non-overlapping grid return of all its windows; the grid's first bar of a window has no prior close and is left out of the down-day check; all coins in the record are used; the plan's minimum counts lead to 'not observable'.
- Size: unusual move +0.56 % (t 1.02, the cases of one day together: 445 days) per case over 3 bars, 0.066 of the coin's usual move (8.79 %); normal drift in its direction +0.40 %, total +0.96 %; 715 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.522 (not below 1), 247 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/103-01.b2_wide-range-day-3-day-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-01.b2_wide-range-day-3-day-rise_1d`
Measure: `measure.py`
