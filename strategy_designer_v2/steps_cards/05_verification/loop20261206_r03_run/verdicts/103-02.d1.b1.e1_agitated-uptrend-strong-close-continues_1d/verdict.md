---
plan: 103-02.d1.b1.e1_agitated-uptrend-strong-close-continues_1d
idea: 103-02.d1.b1.e1_agitated-uptrend-strong-close-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2078 of 2078; 90 % needed).
Evidence:
- Main measure: slope of 3-day forward return minus coin's normal 3-day drift on forecast, rising agitated grid bars: 0.000894203; day-clustered OLS slope t: 1.60653 (threshold: t >= 2 confirms (with mean excess of forecast>0 grid bars above 0); t <= -2 rejects)
- Supporting check: mean 3-day return minus normal drift on grid bars with forecast > 0: 0.000748705, passed: True
- Counts: grid bars with forecast above 0: 684, distinct days: 359, regime grid bars: 1373
- Decided by: The slope's t is between -2 and 2.
- Reading: Grid is positions 0,3,6,... of each window kept when regime_trend is rising and regime_agitation is agitated, all such bars (forecast 0 included) enter the OLS slope, the normal drift is the coin's mean non-overlapping 3-bar return over all its windows, and the t uses day-clustered standard errors (residual-weighted deviations summed per UTC day, G/(G-1) correction).
- Size: unusual move -0.08 % (t -0.18, the cases of one day together: 598 days) per case over 3 bars, -0.002 of the coin's usual move (8.79 %); normal drift in its direction +0.39 %, total +0.31 %; 1076 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.607 (not below 1), 359 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/103-02.d1.b1.e1_agitated-uptrend-strong-close-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/103-02.d1.b1.e1_agitated-uptrend-strong-close-continues_1d`
Measure: `measure.py`
