---
plan: 110-02_close-recovery-off-low_1d
idea: 110-02_close-recovery-off-low
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2705 of 2705; 90 % needed).
Evidence:
- Main measure: slope t of 3-day excess return (vs holding) on forecast, falling-agitated grid bars: -0.000804892; slope t (day-clustered): -1.20183 (threshold: confirm if slope t >= 2 and top-third excess > 0; reject if slope t <= -2)
- Supporting check: top-third-by-forecast mean 3-day excess return > 0: -0.00625689, passed: False
- Counts: grid cases: 889, distinct days: 301
- Decided by: Inconclusive: the slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.202 (below 1), 889 cases (30 needed).
- Reading: Grid = rows 0,3,6,... of each window kept when that bar is falling-agitated (regime columns), including bars whose forecast is 0; holding = coin's mean non-overlapping 3-bar return over all its windows; slope t uses a day-clustered standard error (x-deviation times residual summed per day, G/(G-1) correction); top third = the ceil(n/3) cases with the largest forecast; the plan's 'inconclusive whatever the t' minimums are reported as 'not observable'.
- Size: unusual move +0.59 % (t 1.32, the cases of one day together: 406 days) per case over 3 bars, 0.065 of the coin's usual move (8.95 %); normal drift in its direction +0.33 %, total +0.92 %; 801 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.202 (below 1), 889 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/110-02_close-recovery-off-low_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/110-02_close-recovery-off-low_1d`
Measure: `measure.py`
