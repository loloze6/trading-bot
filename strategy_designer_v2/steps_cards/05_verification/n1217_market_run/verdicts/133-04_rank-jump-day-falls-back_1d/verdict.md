---
plan: 133-04_rank-jump-day-falls-back_1d
idea: 133-04_rank-jump-day-falls-back
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual move per case, short direction, 3 bars: 0.00085985; t of the mean (cases of one day summed): 0.507878 (threshold: confirm: mean > 0 with t >= 2 (cases of one day summed); reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move of larger-|forecast| half minus smaller half: -0.00273647, passed: False
- Counts: cases: 7515, distinct days carrying cases: 2944
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean), meeting neither confirm nor reject. No effect (common/verdicts.md): t in the idea's direction +0.508 (below 1), 2944 cases (30 needed).
- Reading: A case is the first short bet (a rise of |forecast| of at least 2 points from its lowest level since the last bet, reset at flat) in each 3-bar grid cell counted from each window's first row, the drift is the coin's mean 3-bar return on that grid over all its windows, the value is the mean per case while t uses day-summed deviations, the larger half is |forecast| strictly above the median, and the plan's 100-day minimum is treated as the minimum count giving 'not observable'.
- Size: unusual move +0.09 % (t 0.51, the cases of one day together: 2944 days) per case over 3 bars, 0.009 of the coin's usual move (9.00 %); normal drift in its direction -0.41 %, total -0.32 %; 7515 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.508 (below 1), 2944 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_market_run/plans/133-04_rank-jump-day-falls-back_1d.md`
Record: `steps_cards/04_backtest/n1217_market_run/backtests/133-04_rank-jump-day-falls-back_1d`
Measure: `measure.py`
