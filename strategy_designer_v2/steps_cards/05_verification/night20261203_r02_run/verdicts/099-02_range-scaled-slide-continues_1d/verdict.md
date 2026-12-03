---
plan: 099-02_range-scaled-slide-continues_1d
idea: 099-02_range-scaled-slide-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2181 of 2181; 90 % needed).
Evidence:
- Main measure: day-clustered t of the slope of 5-bar excess return on depth below the 30-bar high: -0.000533966; OLS slope t, cases of one day summed: -0.196125 (threshold: confirm: slope <= 0 with t <= -2 (and deepest third mean excess < 0); reject: slope > 0 with t >= +2)
- Supporting check: mean excess 5-bar return of the deepest third of depth below 0: -0.00365413, passed: True
- Counts: non-overlapping cases: 494, distinct days: 248
- Decided by: |t| < 2 (or the slope's sign and t disagree), meeting neither confirm nor reject (inconclusive rule) No effect (common/verdicts.md): t in the idea's direction +0.196 (below 1), 494 cases (30 needed).
- Reading: Cases are the bars at positions 0,5,10,... of each window that are choppy-calm per the regime columns, with depth taken as the recorded component (recomputed from 30 in-window bars where not recorded) oriented so larger = deeper, the slope's t uses day-clustered errors (residual-weighted deviations summed per day), and the deepest third is cases with depth at or above the 2/3 quantile.
- Size: unusual move +0.16 % (t 0.23, the cases of one day together: 265 days) per case over 5 bars, 0.019 of the coin's usual move (11.05 %); normal drift in its direction -0.34 %, total -0.18 %; 385 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.196 (below 1), 494 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/099-02_range-scaled-slide-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/099-02_range-scaled-slide-continues_1d`
Measure: `measure.py`
