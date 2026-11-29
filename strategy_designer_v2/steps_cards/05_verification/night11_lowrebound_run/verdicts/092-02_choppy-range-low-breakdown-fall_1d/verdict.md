---
plan: 092-02_choppy-range-low-breakdown-fall_1d
idea: 092-02_choppy-range-low-breakdown-fall
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short gain (-forecast/10) x -(5-day return - coin mean 5-day return): 0.00310975; day-grouped t of the mean: 0.526191 (threshold: confirm t >= 2 over >= 100 cases with supporting difference < 0; reject t <= -2 over >= 100 cases)
- Supporting check: mean excess 5-day return, largest third minus smallest third by forecast size: -0.001233, passed: True
- Counts: cases: 1140, days: 408
- Decided by: The mean short gain's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.526 (below 1), 1140 cases (30 needed).
- Reading: Choppy profile taken as a 60-bar close change within +/-10 % (recomputed from the window's prices, the recorded regime 'unknown' where 60 earlier bars are missing) and closeness as any recorded proximity above 0; the coin's mean 5-day return is the mean over the non-overlapping 5-bar grid of all its windows; the day-grouped t sums deviations per calendar day with a G/(G-1) correction; thirds are split by rank of |forecast| (stable sort) into three near-equal groups; the plan's 'fewer than 100 cases' is reported as not observable per the workflow.
- Size: unusual move +0.38 % (t 0.98, the cases of one day together: 800 days) per case over 5 bars, 0.026 of the coin's usual move (12.57 %); normal drift in its direction -0.67 %, total -0.29 %; 1281 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.526 (below 1), 1140 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_lowrebound_run/plans/092-02_choppy-range-low-breakdown-fall_1d.md`
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/092-02_choppy-range-low-breakdown-fall_1d`
Measure: `measure.py`
