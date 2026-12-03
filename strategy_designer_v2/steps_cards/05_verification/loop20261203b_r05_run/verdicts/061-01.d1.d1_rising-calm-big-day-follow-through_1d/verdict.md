---
plan: 061-01.d1.d1_rising-calm-big-day-follow-through_1d
idea: 061-01.d1.d1_rising-calm-big-day-follow-through
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1585 of 1585; 90 % needed).
Evidence:
- Main measure: OLS slope of in-regime 5-bar excess return on forecast: 0.00121877; OLS slope t: 1.88141 (threshold: slope t >= 2 (with supporting mean > 0) to confirm; slope t <= -2 to reject)
- Supporting check: mean excess 5-bar return on grid bars with forecast > 0: 0.00754577, passed: True
- Counts: grid cases with forecast > 0: 301, in-regime grid cases: 583
- Decided by: The slope's t is between -2 and 2.
- Reading: The coin's mean 5-bar return is taken over all its non-overlapping grid cells in all windows (any regime), and both the 100 forecast>0 cases and the parenthetical 300 in-regime cases are applied as minimum counts.
- Size: unusual move +0.41 % (t 0.72, the cases of one day together: 366 days) per case over 5 bars, 0.014 of the coin's usual move (10.58 %); normal drift in its direction +0.86 %, total +1.27 %; 579 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.881 (not below 1), 301 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/061-01.d1.d1_rising-calm-big-day-follow-through_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/061-01.d1.d1_rising-calm-big-day-follow-through_1d`
Measure: `measure.py`
