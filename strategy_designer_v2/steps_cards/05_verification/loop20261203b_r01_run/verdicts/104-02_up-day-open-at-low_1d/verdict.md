---
plan: 104-02_up-day-open-at-low_1d
idea: 104-02_up-day-open-at-low
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1064 of 1064; 90 % needed).
Evidence:
- Main measure: slope of the 3-bar return after the case minus the coin's mean 3-bar return, regressed on the case's forecast: 0.00291274; OLS slope t, day-clustered: 2.09146 (threshold: slope t >= 2 (with supporting check) confirms; t <= -2 rejects; else inconclusive)
- Supporting check: forecast-weighted mean excess 3-bar return over all cases > 0: -0.000744059, passed: False
- Counts: cases: 651, distinct days: 453
- Decided by: The slope's t is 2 or more but the supporting check fails (weighted mean excess return not above 0).
- Reading: The situation is an up day read from prices (close > open, as the detector's drop = 0 and body > 0 rule), long side; a case is the first bar with forecast > 0 in each 3-bar grid cell counted from each window's first row, kept only when its 3-bar return lies inside the window; the coin's mean 3-bar return is over the non-overlapping grid samples of all its windows; the slope's t is a day-clustered (cases' score terms summed per day, G/(G-1) corrected) OLS t; the plan's 'fewer than 100 cases or 60 distinct days' minimum is applied as 'not observable'.
- Size: unusual move -0.31 % (t -0.77, the cases of one day together: 430 days) per case over 3 bars, -0.035 of the coin's usual move (8.52 %); normal drift in its direction +0.56 %, total +0.25 %; 586 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.091 (not below 1), 651 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r01_run/plans/104-02_up-day-open-at-low_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r01_run/backtests/104-02_up-day-open-at-low_1d`
Measure: `measure.py`
