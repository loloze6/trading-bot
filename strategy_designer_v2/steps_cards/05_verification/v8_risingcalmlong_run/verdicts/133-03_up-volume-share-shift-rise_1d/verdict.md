---
plan: 133-03_up-volume-share-shift-rise_1d
idea: 133-03_up-volume-share-shift-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1464 of 1464; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar forward excess return on forecast, in-regime grid bars: 0.00057825; slope t (day-clustered): 0.467051 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: in-regime grid cases: 616, in-regime grid cases with forecast above 0: 269
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.467 (below 1), 269 cases (30 needed).
- Reading: Grid = rows 0,5,10,... of each window with close[t+5] inside the window; the coin's mean is the mean of its grid 5-bar returns over all windows (all regimes); the slope is OLS with intercept and its t uses day-clustered (CR1) standard errors so same-day cases count as one; the situation check counts an active bar as agreeing when forecast > 0 and the raw up-volume-share change > 0 (regime left to the regime columns); unmet minimum counts give 'not observable' per the workflow rule.
- Size: unusual move +1.89 % (t 2.20, the cases of one day together: 250 days) per case over 5 bars, 0.151 of the coin's usual move (11.88 %); normal drift in its direction +0.94 %, total +2.83 %; 336 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.467 (below 1), 269 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/133-03_up-volume-share-shift-rise_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/133-03_up-volume-share-shift-rise_1d`
Measure: `measure.py`
