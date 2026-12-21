---
plan: 136-01_choppy-market-fall-rebound_1d
idea: 136-01_choppy-market-fall-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (3408 of 3408; 90 % needed).
Evidence:
- Main measure: t of the slope of choppy-grid 2-day excess return on forecast: 2.35773; OLS slope t, day-clustered (slope=0.0005137623181294142): 2.35773 (threshold: confirm if t >= 2 (with positive mean excess on forecast > 0); reject if t <= -2)
- Supporting check: mean 2-day excess return on choppy grid bars with forecast > 0: 0.00371154, passed: True
- Counts: choppy grid bars: 3421, days with forecast > 0: 843, grid bars with forecast > 0: 1686, days (clusters): 1415
- Decided by: The slope's t is 2 or more and the mean excess return on forecast > 0 grid bars is positive.
- Reading: Cases of one day are pooled through day-clustered (CR1) standard errors of the OLS slope; the grid is positions 0,2,4,... of each window, kept when regime_trend is 'choppy' and t+2 is in the window; holding is the coin's mean 2-day return on that grid over all its windows; '40 days with forecast > 0' counts distinct UTC dates among choppy grid bars with forecast > 0; and a missing minimum gives 'not observable'.
- Size: unusual move +0.24 % (t 1.05, the cases of one day together: 1162 days) per case over 2 bars, 0.039 of the coin's usual move (7.40 %); normal drift in its direction +0.32 %, total +0.57 %; 2105 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +1.276 on the check half (2022 onward) against +2.358 on every window
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01_choppy-market-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01_choppy-market-fall-rebound_1d`
Measure: `measure.py`
