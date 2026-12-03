---
plan: 064-01.g2.c2_volume-growth-fades-over-weeks_1d
idea: 064-01.g2.c2_volume-growth-fades-over-weeks
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3795 of 3795; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of 20-bar forward return minus coin drift on forecast, in-regime grid bars: 0.0030267; OLS slope t: 1.69594 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive; at least 30 independent 20-bar cases in regime)
- Supporting check: none
- Counts: independent 20-bar cases in the regime: 180
- Decided by: Inconclusive rule: the t lies between -2 and 2.
- Reading: Regression includes an intercept; 'recorded forecast' means a non-missing forecast (zeros kept); the regime is regime_trend == 'rising' and regime_agitation == 'agitated'; the drift is the mean of each coin's 20-bar returns on the non-overlapping grid of all its windows; the plan's 'fewer than 30 cases' rule is reported as 'not observable' per the workflow; situation agreement counts active bars whose forecast sign is opposite the raw log volume ratio's sign (raw recomputed from volume only where unrecorded).
- Size: unusual move +0.31 % (t 0.12, the cases of one day together: 147 days) per case over 20 bars, -0.012 of the coin's usual move (23.73 %); normal drift in its direction +0.56 %, total +0.87 %; 183 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.696 (not below 1), 180 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c2_volume-growth-fades-over-weeks_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c2_volume-growth-fades-over-weeks_1d`
Measure: `measure.py`
