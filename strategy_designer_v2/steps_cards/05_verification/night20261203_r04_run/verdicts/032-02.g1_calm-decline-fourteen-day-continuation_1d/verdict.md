---
plan: 032-02.g1_calm-decline-fourteen-day-continuation_1d
idea: 032-02.g1_calm-decline-fourteen-day-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3512 of 3512; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-bar excess return on fall depth (-post_pipeline_value of fall14): 0.000436914; OLS t, clustered by day: 0.790301 (threshold: confirm: slope < 0 with day-clustered t <= -2 and supporting check passes; reject: slope > 0 with t >= +2)
- Supporting check: mean short-signed excess 3-bar return > 0: 0.00279077, passed: True
- Counts: independent cases: 1161, distinct days: 400
- Decided by: Inconclusive rule: the slope's t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -0.790 (below 1), 1161 cases (30 needed).
- Reading: Situation check uses only the 14-bar fall (raw fall14 < 0) on the short side, the regime being checked by code; cases are grid bars (positions 0,3,6,... of each window) with forecast < 0 and regime_trend == 'falling' and regime_agitation == 'calm' and a close 3 bars later in the same window; the coin's mean 3-bar return is the mean over its grid returns of all windows; the t uses CR1 day-clustered standard errors (days = UTC dates); the plan's 'fewer than 30 cases or days' rule is applied as the minimum counts, giving 'not observable'.
- Size: unusual move +0.40 % (t 1.09, the cases of one day together: 431 days) per case over 3 bars, 0.045 of the coin's usual move (8.36 %); normal drift in its direction -0.19 %, total +0.22 %; 860 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.790 (below 1), 1161 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/032-02.g1_calm-decline-fourteen-day-continuation_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/032-02.g1_calm-decline-fourteen-day-continuation_1d`
Measure: `measure.py`
