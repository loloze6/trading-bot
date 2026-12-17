---
plan: 133-01.b2_tested-low-more-coins_1d
idea: 133-01.b2_tested-low-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move of short cases (fall positive): 0.00961619; t (cases of one day pooled): 2.33046 (threshold: confirm: mean > 0 with t >= 2 over >= 30 case-days and supporting check passes; reject: mean < 0 with t <= -2 over >= 30 case-days)
- Supporting check: mean unusual move, |forecast| above median minus at/below median: None, passed: False
- Counts: case-days: 459, cases: 576
- Decided by: A positive main measure with t >= 2 where the supporting check fails is inconclusive.
- Reading: The situation is the touch raw value (recorded, else rebuilt from prices) above 0, the close below its close 5 bars earlier, and at least 3 swing lows (2-bar pivots, 90-bar lookback, any swing low within 1.5 % of the highest one under the close) with the short side, each price condition judged only where the window holds enough bars and not counted against agreement otherwise; a case is the first short bet (rise of -forecast by >= 2 points from its lowest level since the last bet, from 0 after flat or side change) in each 5-bar grid cell from each window's first row, with drift the coin's mean non-overlapping 5-bar return over all its windows and day-clustered t; counts use case-days.
- Size: unusual move +0.96 % (t 2.33, the cases of one day together: 459 days) per case over 5 bars, 0.066 of the coin's usual move (11.99 %); normal drift in its direction -0.63 %, total +0.33 %; 576 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.330 (not below 1), 459 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-01.b2_tested-low-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-01.b2_tested-low-more-coins_1d`
Measure: `measure.py`
