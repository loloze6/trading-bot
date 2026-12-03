---
plan: 097-03_rise-times-close-height-fade_1d
idea: 097-03_rise-times-close-height-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1312 of 1312; 90 % needed).
Evidence:
- Main measure: mean 2-day unusual move of short cases (day-pooled): 0.000351395; t of the mean, cases pooled by day: 0.117233 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, larger minus smaller |forecast| half: -0.0102773, passed: False
- Counts: distinct days carrying cases: 498, cases: 781
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.117 (below 1), 498 cases (30 needed).
- Reading: Short bets are rises of -forecast by >= 2 points from its lowest level since the last bet (reset to 0 when flat), the first bet in each 2-bar grid cell of a window is the case, its return is close[t+2]/close[t]-1 inside the window, the drift is the coin's mean non-overlapping 2-bar return over all its windows, the day-pooled t uses per-day summed deviations with a D/(D-1) correction, the median split puts |forecast| above the median in the larger half and at or below it in the smaller half, and the plan's 30-day minimum gives 'not observable'.
- Size: unusual move +0.04 % (t 0.12, the cases of one day together: 498 days) per case over 2 bars, 0.013 of the coin's usual move (6.62 %); normal drift in its direction -0.14 %, total -0.10 %; 781 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.117 (below 1), 498 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/097-03_rise-times-close-height-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/097-03_rise-times-close-height-fade_1d`
Measure: `measure.py`
