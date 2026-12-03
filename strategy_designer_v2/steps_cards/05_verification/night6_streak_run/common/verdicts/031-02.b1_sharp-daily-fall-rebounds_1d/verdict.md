---
plan: 031-02.b1_sharp-daily-fall-rebounds_1d
idea: 031-02.b1_sharp-daily-fall-rebounds
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of excess 2-day return on forecast (forecast > 0, non-overlapping grid): 0.000244663; OLS slope t, day-clustered (CR1): 1.01698 (threshold: slope t >= 2 confirms (with positive mean excess), t <= -2 rejects; day-clustered t)
- Supporting check: mean excess 2-day return on grid bars with forecast > 0 is above 0: 0.00046251, passed: True
- Counts: grid bars with forecast above 0: 13382, distinct days: 1672
- Decided by: The slope's t is between -2 and 2.
- Reading: Grid at positions 0,2,4,... of each window with a full 2-bar return inside it; normal drift = coin's mean 2-day return over all its grid bars in all windows; regression with intercept, slope t from day-clustered (UTC date of the bar) CR1 standard errors; the plan's 'fewer is inconclusive' minimum is reported as 'not observable' per the workflow rule.
- Size: unusual move -0.01 % (t -0.05, the cases of one day together: 2570 days) per case over 2 bars, -0.001 of the coin's usual move (7.53 %); normal drift in its direction +0.26 %, total +0.25 %; 16031 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.017 (not below 1), 1672 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_streak_run/plans/031-02.b1_sharp-daily-fall-rebounds_1d.md`
Record: `steps_cards/04_backtest/night6_streak_run/common/backtests/031-02.b1_sharp-daily-fall-rebounds_1d`
Measure: `measure.py`
