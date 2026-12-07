---
plan: 102-01_days-since-new-low-rise_1d
idea: 102-01_days-since-new-low-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2605 of 2605; 90 % needed).
Evidence:
- Main measure: OLS slope of excess 5-bar return on forecast, in regime: -0.00156387; OLS slope t: -1.92758 (threshold: confirm: slope t >= 2 and top-minus-bottom-third excess return > 0; reject: slope t <= -2; at least 150 grid cases on at least 60 distinct days)
- Supporting check: top-minus-bottom-third mean excess 5-bar return (Welch t -1.976): -0.0218293, passed: False
- Counts: grid cases in the regime: 526, distinct days: 179
- Decided by: Inconclusive rule: slope t between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.928 (below 1), 526 cases (30 needed).
- Reading: Grid = rows 0,5,10,... of each window, a case kept if its start bar is falling and agitated and close 5 bars later is in the window; coin mean = mean of all its grid 5-bar returns over all windows; thirds = the n//3 lowest and n//3 highest forecasts after a stable sort; the plan's minimum counts lead to 'not observable' as the workflow states.
- Size: unusual move +0.55 % (t 0.90, the cases of one day together: 315 days) per case over 5 bars, 0.045 of the coin's usual move (11.92 %); normal drift in its direction +0.58 %, total +1.14 %; 474 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.928 (below 1), 526 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/102-01_days-since-new-low-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/102-01_days-since-new-low-rise_1d`
Measure: `measure.py`
