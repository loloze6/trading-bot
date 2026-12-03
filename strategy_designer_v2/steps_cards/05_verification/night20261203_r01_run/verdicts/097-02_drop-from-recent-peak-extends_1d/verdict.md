---
plan: 097-02_drop-from-recent-peak-extends_1d
idea: 097-02_drop-from-recent-peak-extends
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2856 of 2856; 90 % needed).
Evidence:
- Main measure: mean of (forecast/10) x excess 10-bar return on regime grid cases: 0.027622; t of the mean (cases of a day summed): 1.61041 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2)
- Supporting check: excess 10-bar return, deeper half minus shallower half (Welch t 0.44): 0.00819228, passed: False
- Counts: grid cases with a nonzero forecast: 255, distinct days: 121
- Decided by: The main t lies between -2 and 2.
- Reading: Situation = recorded raw drop > 0 (price rebuild where missing) with forecast < 0; grid = rows 0,10,20,... of each window with a full 10-bar return; coin mean 10-bar return over all its windows' grid; main t = mean over cases with standard error from per-day summed deviations; deeper half = |forecast| strictly above the median; the plan's minimum (30 cases on 30 distinct days) is applied as 'not observable'.
- Size: unusual move +1.53 % (t 1.26, the cases of one day together: 250 days) per case over 10 bars, 0.094 of the coin's usual move (15.04 %); normal drift in its direction -1.47 %, total +0.07 %; 386 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.610 (not below 1), 255 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/097-02_drop-from-recent-peak-extends_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/097-02_drop-from-recent-peak-extends_1d`
Measure: `measure.py`
