---
plan: 122-04_steep-decline-keeps-falling_1d
idea: 122-04_steep-decline-keeps-falling
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1427 of 1427; 90 % needed).
Evidence:
- Main measure: OLS slope of 7-bar forward excess return (r7 minus coin drift) on recorded forecast, regime grid bars pooled: -0.00113701; OLS slope t: -1.01107 (threshold: confirm: slope t >= 2 with supporting check > 0; reject: slope t <= -2)
- Supporting check: |forecast|-weighted mean of -(r7 - drift) over grid cases with forecast < 0: -0.0158232, passed: False
- Counts: independent grid cases with a forecast below 0: 203, regime grid cases in the regression: 365
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.011 (below 1), 203 cases (30 needed).
- Reading: Regime bars are grid bars (positions 0, 7, 14, ... of each window with a full 7-bar forward return) whose regime_trend is 'falling' and regime_agitation 'agitated', including those with forecast 0 in the regression; the drift is each coin's mean 7-bar return on that grid over all its windows; the slope's t is the ordinary least-squares t; the minimum of 30 counts grid cases with a forecast below 0.
- Size: unusual move -0.16 % (t -0.19, the cases of one day together: 164 days) per case over 7 bars, -0.014 of the coin's usual move (13.90 %); normal drift in its direction -0.78 %, total -0.94 %; 245 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.011 (below 1), 203 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/122-04_steep-decline-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/122-04_steep-decline-keeps-falling_1d`
Measure: `measure.py`
