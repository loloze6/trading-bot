---
plan: 075-01.d1_heavy-volume-down-day-rebound_1d
idea: 075-01.d1_heavy-volume-down-day-rebound
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day excess return on forecast, case days summed: 0.00071559; OLS slope t: 6.61016 (threshold: slope t >= 2 (with mean excess > 0) confirms; slope t <= -2 rejects)
- Supporting check: mean excess next-day return over case bars > 0: 0.00368106, passed: True
- Counts: distinct case days: 2247, case bars: 10108
- Decided by: The slope's t is 2 or more and the mean excess next-day return over the cases is above 0.
- Reading: Situation recomputed as close[t]/close[t-1]-1 < 0 and volume / mean of the 20 prior volumes > 1 (recorded heavy_vol raw value + 1 where present), active bars without a computable situation (first bars of a window) left out; cases with the same UTC day are summed (both excess return and forecast) into one observation for an OLS slope t; the plan's 300-day minimum, if not reached, gives 'not observable'.
- Size: unusual move +0.28 % (t 1.68, the cases of one day together: 1893 days) per case over 1 bars, 0.053 of the coin's usual move (5.44 %); normal drift in its direction +0.14 %, total +0.42 %; 7239 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night9_fallcalmwide_run/plans/075-01.d1_heavy-volume-down-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night9_fallcalmwide_run/common/backtests/075-01.d1_heavy-volume-down-day-rebound_1d`
Measure: `measure.py`
