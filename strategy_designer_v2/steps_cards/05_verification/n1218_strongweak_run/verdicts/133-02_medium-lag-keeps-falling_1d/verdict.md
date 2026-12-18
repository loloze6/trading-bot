---
plan: 133-02_medium-lag-keeps-falling_1d
idea: 133-02_medium-lag-keeps-falling
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual move per short case over 14 bars (short side): 0.00476941; t of the mean, cases of one day summed: 0.673235 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: slope of 14-bar return minus drift on forecast, grid bars with forecast < 0: -0.00209913, passed: False
- Counts: distinct days with cases: 1013, cases: 1516, grid bars in the regression: 1044
- Decided by: The t is between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.673 (below 1), 1013 cases (30 needed).
- Reading: A short bet is a fall of the forecast of at least 2 points from its highest negative level since the last bet (from 0 after a flat), the first per 14-bar grid cell, cases whose 14 bars run past the window's end are dropped, the drift is each coin's mean 14-bar grid return over all its windows, the day-clustered t uses a D/(D-1) correction, and the plan's 30-day minimum maps to 'not observable'.
- Size: unusual move +0.48 % (t 0.67, the cases of one day together: 1013 days) per case over 14 bars, 0.011 of the coin's usual move (20.61 %); normal drift in its direction -2.01 %, total -1.54 %; 1516 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.673 (below 1), 1013 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-02_medium-lag-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-02_medium-lag-keeps-falling_1d`
Measure: `measure.py`
