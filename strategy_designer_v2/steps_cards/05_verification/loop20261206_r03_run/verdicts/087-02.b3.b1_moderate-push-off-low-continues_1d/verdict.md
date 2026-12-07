---
plan: 087-02.b3.b1_moderate-push-off-low-continues_1d
idea: 087-02.b3.b1_moderate-push-off-low-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2167 of 2167; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 3-bar return over holding (grid, forecast > 0, before costs): 0.00142344; t of the forecast-weighted mean: 0.37086 (threshold: confirm: > 0 with t >= 2 and slope check passes; reject: < 0 with t <= -2 or slope < 0 with t <= -2)
- Supporting check: OLS slope of excess 3-bar return on forecast, positive with t >= 1: 2.32566, passed: True
- Counts: grid cases with forecast > 0: 732
- Decided by: Inconclusive: weighted mean excess t = 0.37 meets neither the confirm nor the reject rule (slope t = 2.33). No effect (common/verdicts.md): t in the idea's direction +0.371 (below 1), 732 cases (30 needed).
- Reading: Situation taken as 0 < raw push <= 1.7320508 with forecast > 0; holding is the coin's mean 3-bar return on the same non-overlapping grid over all its windows; the weighted mean's t uses the heteroskedasticity-robust standard error sqrt(n/(n-1) * sum(w^2 (x-m)^2)) / sum(w); the slope is ordinary least squares of excess return on forecast with its usual t; the plan's minimum of 50 cases is applied as 'not observable'.
- Size: unusual move +0.01 % (t 0.02, the cases of one day together: 600 days) per case over 3 bars, 0.012 of the coin's usual move (8.79 %); normal drift in its direction +0.38 %, total +0.39 %; 1014 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.371 (below 1), 732 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/087-02.b3.b1_moderate-push-off-low-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/087-02.b3.b1_moderate-push-off-low-continues_1d`
Measure: `measure.py`
