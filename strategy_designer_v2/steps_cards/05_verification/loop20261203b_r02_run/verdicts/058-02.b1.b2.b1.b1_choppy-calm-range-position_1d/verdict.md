---
plan: 058-02.b1.b2.b1.b1_choppy-calm-range-position_1d
idea: 058-02.b1.b2.b1.b1_choppy-calm-range-position
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2783 of 2783; 90 % needed).
Evidence:
- Main measure: slope of the 5-bar excess return on the forecast, choppy calm grid bars: 0.000121561; slope t, day-clustered: 0.270082 (threshold: slope t >= +2 (with supporting check) confirms; t <= -2 rejects; else inconclusive)
- Supporting check: mean excess 5-bar return, forecast > +5 minus forecast < -5: 0.00589216, passed: True
- Counts: grid cases in the regime: 537, days: 257
- Decided by: The slope's t lies between -2 and +2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.270 (below 1), 537 cases (30 needed).
- Reading: Grid cases in the regime are counted as the choppy-calm grid bars with a forecast and a full 5-bar forward return inside the window, the coin's mean 5-bar return is taken over all its grid bars in all windows, the slope is OLS with intercept and its t uses a day-clustered (CR1) standard error, the supporting check fails when either group is empty, and the plan's minimum of 100 cases over 30 days is applied as 'not observable'.
- Size: unusual move +0.20 % (t 0.36, the cases of one day together: 393 days) per case over 5 bars, 0.012 of the coin's usual move (11.34 %); normal drift in its direction +0.05 %, total +0.25 %; 560 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.270 (below 1), 537 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/058-02.b1.b2.b1.b1_choppy-calm-range-position_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/058-02.b1.b2.b1.b1_choppy-calm-range-position_1d`
Measure: `measure.py`
