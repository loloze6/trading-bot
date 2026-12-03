---
plan: 087-02.b1_scaled-three-day-rise-continues_1d
idea: 087-02.b1_scaled-three-day-rise-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1430 of 1430; 90 % needed).
Evidence:
- Main measure: mean excess 3-bar forward return on grid bars with forecast > 0: -0.00292687; t of the mean, cases summed per day: -0.441403 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 3-bar return on forecast (> 0): 0.00102077, passed: True
- Counts: non-overlapping cases with a forecast above 0: 466, days with cases: 235
- Decided by: t lies between -2 and 2, which the plan reads as inconclusive whatever the slope. No effect (common/verdicts.md): t in the idea's direction -0.441 (below 1), 235 cases (30 needed).
- Reading: Situation bars are those whose raw scaled 3-day return (last_history_value, or the in-window 3-bar return where unrecorded) is above 0 with a positive forecast; the coin's mean 3-bar return is taken on the same non-overlapping grid over all its windows; the day-clustered t uses SE = sqrt(D/(D-1) * sum over days of the summed deviations squared) / n; the plan's 'fewer than 30 cases' rule is reported as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move +0.10 % (t 0.17, the cases of one day together: 262 days) per case over 3 bars, 0.017 of the coin's usual move (8.25 %); normal drift in its direction +0.34 %, total +0.44 %; 410 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.441 (below 1), 235 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/087-02.b1_scaled-three-day-rise-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/087-02.b1_scaled-three-day-rise-continues_1d`
Measure: `measure.py`
