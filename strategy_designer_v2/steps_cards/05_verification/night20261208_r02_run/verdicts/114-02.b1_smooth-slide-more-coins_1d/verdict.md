---
plan: 114-02.b1_smooth-slide-more-coins_1d
idea: 114-02.b1_smooth-slide-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 14-bar excess return on forecast (forecast < 0 grid cases): 0.000190695; day-clustered OLS slope t: 0.170509 (threshold: confirm: slope > 0 with day-clustered t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: mean position-signed 14-bar excess return on grid cases with forecast <= -10: 0.0135849, passed: True
- Counts: grid cases with forecast below 0: 1105, grid cases at or below -10: 367, days of the forecast-below-0 grid cases: 207
- Decided by: The slope's t is strictly between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.171 (below 1), 207 cases (30 needed).
- Reading: Grid cases need a full 14-bar forward return inside their window; holding is each coin's mean 14-bar return over all its windows' grid bars; the slope's t uses day-clustered (sandwich) standard errors without small-sample correction; the plan's minimum counts, which it calls inconclusive, give 'not observable' as the workflow requires.
- Size: unusual move +1.60 % (t 2.00, the cases of one day together: 627 days) per case over 14 bars, 0.063 of the coin's usual move (20.26 %); normal drift in its direction -2.36 %, total -0.75 %; 1169 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.171 (below 1), 207 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-02.b1_smooth-slide-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-02.b1_smooth-slide-more-coins_1d`
Measure: `measure.py`
