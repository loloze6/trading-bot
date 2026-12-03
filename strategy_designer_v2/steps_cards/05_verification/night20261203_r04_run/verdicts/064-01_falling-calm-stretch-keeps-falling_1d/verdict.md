---
plan: 064-01_falling-calm-stretch-keeps-falling_1d
idea: 064-01_falling-calm-stretch-keeps-falling
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3654 of 3654; 90 % needed).
Evidence:
- Main measure: t of the OLS slope of excess 5-bar return on forecast (falling calm grid cases, forecast < 0): 0.79698; OLS slope t: 0.79698 (threshold: confirm: slope > 0 with t >= 2 and supporting mean > 0; reject: slope t <= -2 or supporting t <= -2)
- Supporting check: mean unusual move in the short direction (minus excess 5-bar return): -0.000759101, passed: False
- Counts: grid cases: 722, distinct days: 243
- Decided by: Neither confirm nor reject rule met (slope t = 0.7969800074042733, supporting mean t = -0.11309137525402654). No effect (common/verdicts.md): t in the idea's direction +0.797 (below 1), 722 cases (30 needed).
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with a full 5-bar forward return inside the window; normal drift is the coin's mean non-overlapping 5-bar return over all its windows; slope t is the ordinary OLS t; the supporting t is the mean over its standard error with deviations summed per UTC day, without small-sample correction; the plan's minimum counts, when unmet, give 'not observable'.
- Size: unusual move +0.44 % (t 0.77, the cases of one day together: 377 days) per case over 5 bars, 0.039 of the coin's usual move (11.22 %); normal drift in its direction -0.37 %, total +0.07 %; 713 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.797 (below 1), 722 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/064-01_falling-calm-stretch-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/064-01_falling-calm-stretch-keeps-falling_1d`
Measure: `measure.py`
