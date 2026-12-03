---
plan: 086-02_down-up-volume-ratio-drift_1d
idea: 086-02_down-up-volume-ratio-drift
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3110 of 3110; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean 5-bar excess return (return minus coin's normal 5-bar drift) of in-regime short grid cells: 0.00858003; t of the weighted mean, one day's cases summed together: 1.10684 (threshold: confirm: negative with t <= -2 (and supporting difference < 0); reject: positive with t >= +2)
- Supporting check: mean excess 5-bar return of in-regime short cells minus that of in-regime forecast = 0 cells: 0.00563137, passed: False
- Counts: short cases on distinct days: 272, short grid cells: 599, in-regime forecast = 0 grid cells: 547
- Decided by: Inconclusive: the t of the weighted mean excess return is between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -1.107 (below 1), 272 cases (30 needed).
- Reading: Several choices are fixed here. In-regime means regime_trend 'falling' and regime_agitation 'calm' on the cell's bar. The normal drift is the coin's mean 5-bar return over all grid cells of all its windows. The supporting means are unweighted. The t clusters the weighted deviations by UTC day with a G/(G-1) correction. The plan's 'fewer than 30 short cases on distinct days' is applied as the minimum count, giving not observable.
- Size: unusual move +0.01 % (t 0.01, the cases of one day together: 416 days) per case over 5 bars, -0.002 of the coin's usual move (11.22 %); normal drift in its direction -0.36 %, total -0.35 %; 559 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.107 (below 1), 272 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/086-02_down-up-volume-ratio-drift_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/086-02_down-up-volume-ratio-drift_1d`
Measure: `measure.py`
