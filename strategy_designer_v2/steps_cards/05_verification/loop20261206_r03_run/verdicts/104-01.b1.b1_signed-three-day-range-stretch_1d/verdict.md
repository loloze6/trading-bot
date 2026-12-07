---
plan: 104-01.b1.b1_signed-three-day-range-stretch_1d
idea: 104-01.b1.b1_signed-three-day-range-stretch
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2143 of 2143; 90 % needed).
Evidence:
- Main measure: slope of 5-bar excess return on forecast (in-regime grid): 0.0020338; t of slope, day-clustered errors: 1.83809 (threshold: slope > 0 with t >= 2 (and supporting check) to confirm; slope < 0 with t <= -2 to reject)
- Supporting check: mean excess 5-bar return on grid bars with forecast > 0: 0.00791228, passed: True
- Counts: grid cases with forecast > 0: 444, distinct days of grid cases with forecast > 0: 210, in-regime grid cases: 817
- Decided by: The slope's |t| is below 2, which the plan calls inconclusive.
- Reading: Situation is the 3-day return close[t]/close[t-3]-1 > 0 computed inside each window (active bars without three prior closes in the window left out) with the recorded raw stretch positive where recorded, on the long side. The coin's mean 5-bar return is the mean over the non-overlapping 5-bar grid of all bars of all its windows. The grid is positions 0, 5, 10, ... from each window's first row, kept only where regime_trend is rising and regime_agitation is agitated. The slope is an OLS with intercept, with day-clustered (CR1) standard errors. The plan's minimum counts, if not reached, give 'not observable'.
- Size: unusual move +0.98 % (t 1.38, the cases of one day together: 404 days) per case over 5 bars, 0.095 of the coin's usual move (11.90 %); normal drift in its direction +0.70 %, total +1.68 %; 611 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.838 (not below 1), 210 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/104-01.b1.b1_signed-three-day-range-stretch_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/104-01.b1.b1_signed-three-day-range-stretch_1d`
Measure: `measure.py`
