---
plan: 098-03_scaled-rise-two-day-giveback_1d
idea: 098-03_scaled-rise-two-day-giveback
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1540 of 1540; 90 % needed).
Evidence:
- Main measure: slope of 2-day forward excess return (over normal 2-day drift) on post_pipeline_value, rising calm bars, non-overlapping 2-bar grid: -0.000147404; slope t, day-clustered: -0.46386 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive; minimum 100 grid bars of nonzero forecast on at least 30 distinct days)
- Supporting check: none
- Counts: grid bars of nonzero forecast: 733, distinct days of those bars: 425, rising calm grid bars in the regression: 1457, distinct days in the regression: 682
- Decided by: Inconclusive rule met: the slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.464 (below 1), 425 cases (30 needed).
- Reading: Normal 2-day drift = the coin's mean non-overlapping 2-bar return over all its windows and regimes; grid bars missing post_pipeline_value are left out; the slope's t uses day-clustered standard errors (CR1, G/(G-1)); 'nonzero forecast' means nonzero post_pipeline_value on the regression's grid bars.
- Size: unusual move +0.23 % (t 0.93, the cases of one day together: 554 days) per case over 2 bars, 0.049 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.05 %; 923 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.464 (below 1), 425 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-03_scaled-rise-two-day-giveback_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-03_scaled-rise-two-day-giveback_1d`
Measure: `measure.py`
