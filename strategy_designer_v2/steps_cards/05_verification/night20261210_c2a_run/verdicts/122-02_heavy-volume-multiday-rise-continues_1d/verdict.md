---
plan: 122-02_heavy-volume-multiday-rise-continues_1d
idea: 122-02_heavy-volume-multiday-rise-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (2515 of 2515; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar return on forecast (situation cases, 5-bar grid): 0.00103016; OLS slope t: 0.972792 (threshold: slope t >= 2 with supporting check to confirm; slope t <= -2 to reject)
- Supporting check: mean excess 5-bar return of cases with forecast > 0: 0.0241667, passed: True
- Counts: situation cases on the grid: 1041, cases with forecast > 0: 475
- Decided by: Inconclusive: the slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.973 (below 1), 475 cases (30 needed).
- Reading: Situation check: the situation is close[t] > close[t-5] inside the window with the raw log 5-vs-30 volume ratio above 0 on the long side, active bars whose close 5 bars earlier is not in the window are left out; criterion: grid cases at positions 0,5,10,... of each window need close[t-5] in the same window, the coin's mean 5-bar return is the mean of its non-overlapping grid 5-bar returns over all its windows, the slope t is the OLS t of excess return on forecast, and the plan's minimum counts, when unmet, give 'not observable'.
- Size: unusual move +2.24 % (t 2.25, the cases of one day together: 478 days) per case over 5 bars, 0.158 of the coin's usual move (11.99 %); normal drift in its direction +0.84 %, total +3.08 %; 629 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.973 (below 1), 475 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/122-02_heavy-volume-multiday-rise-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/122-02_heavy-volume-multiday-rise-continues_1d`
Measure: `measure.py`
