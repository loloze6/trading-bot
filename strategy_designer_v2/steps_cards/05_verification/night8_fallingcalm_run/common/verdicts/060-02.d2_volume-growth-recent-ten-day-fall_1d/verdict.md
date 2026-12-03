---
plan: 060-02.d2_volume-growth-recent-ten-day-fall_1d
idea: 060-02.d2_volume-growth-recent-ten-day-fall
fit: exact
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next 5-day return minus coin's mean 5-day return on the forecast: 0.000623298; OLS slope t, day-clustered: 1.79199 (threshold: confirm: slope > 0 with t >= 2 on >= 100 cases; reject: slope < 0 with t <= -2 on >= 100 cases)
- Supporting check: none
- Counts: cases: 2895, days: 427
- Decided by: Inconclusive rule: the t lies between -2 and 2 on at least 100 cases.
- Reading: The situation is the 10-day close-to-close return below 0 computed inside each window (the recorded regime 'mean_reversion' stands in on a window's first 10 bars) and the side is the sign of the raw log volume ratio; the regression has an intercept, its t uses standard errors clustered by calendar day (CR1), the coin's mean 5-day return is taken on the non-overlapping grid of all its windows, and the plan's 100 cases is treated as a minimum count (not observable below it).
- Size: unusual move +0.55 % (t 2.10, the cases of one day together: 1182 days) per case over 5 bars, 0.049 of the coin's usual move (12.26 %); normal drift in its direction -0.15 %, total +0.40 %; 2894 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.792 (not below 1), 2895 cases (30 needed)
Plan: `steps_cards/03_test_plan/night8_fallingcalm_run/plans/060-02.d2_volume-growth-recent-ten-day-fall_1d.md`
Record: `steps_cards/04_backtest/night8_fallingcalm_run/common/backtests/060-02.d2_volume-growth-recent-ten-day-fall_1d`
Measure: `measure.py`
