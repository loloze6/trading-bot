---
plan: 092-01_flat-month-low-breakdown-fall_1d
idea: 092-01_flat-month-low-breakdown-fall
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move per short case vs holding the coin: 0.00498983; t of the mean, cases clustered by day: 1.03605 (threshold: mean > 0 with day-clustered t >= 2 to confirm; mean < 0 with t <= -2 to reject)
- Supporting check: mean unusual move, flatter half (|forecast| above median) minus other half: None, passed: None
- Counts: distinct days carrying cases: 663, cases: 1407
- Decided by: The t lies between -2 and 2.
- Reading: Donchian position recomputed as (close - mid)/(half range) over the window's last 30 closes including the current one, falling back to the recorded regime on the first 29 bars of a window; a case is the first short bet (rise of |forecast| on the short side by >= 2 from its trough since the last bet, reset at flat) in each 5-bar grid cell from the window's first row; drift is the coin's mean non-overlapping 5-bar return over all its windows; t is cluster-robust by UTC day with G/(G-1) correction; the flatter half is |forecast| above the median, the other half at or below; the plan's 30-distinct-day count is applied as the minimum count (not observable).
- Size: unusual move +0.50 % (t 1.04, the cases of one day together: 663 days) per case over 5 bars, 0.025 of the coin's usual move (12.57 %); normal drift in its direction -0.56 %, total -0.06 %; 1407 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.036 (not below 1), 663 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_lowrebound_run/plans/092-01_flat-month-low-breakdown-fall_1d.md`
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/092-01_flat-month-low-breakdown-fall_1d`
Measure: `measure.py`
