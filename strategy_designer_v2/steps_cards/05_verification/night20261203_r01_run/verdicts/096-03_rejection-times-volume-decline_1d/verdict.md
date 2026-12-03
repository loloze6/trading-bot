---
plan: 096-03_rejection-times-volume-decline_1d
idea: 096-03_rejection-times-volume-decline
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (496 of 496; 90 % needed).
Evidence:
- Main measure: OLS slope of drift-adjusted 3-bar return on abs forecast: -0.00323577; day-clustered OLS slope t: -1.52404 (threshold: confirm: slope < 0 with day-clustered t <= -2 and supporting check passes; reject: slope > 0 with t >= +2; else inconclusive; minimum 30 cases on 20 distinct days)
- Supporting check: mean drift-adjusted 3-bar fall of the cases > 0: -0.0101695, passed: False
- Counts: cases: 137, distinct days: 117
- Decided by: The slope's |t| is below 2: inconclusive rule.
- Reading: Cases are short bets (forecast magnitude rising >= 2 points from its lowest level since the last bet) on bars in the plan's rising-agitated regime read from regime_trend/regime_agitation, first such bet per 3-bar grid cell of each window; the t is the OLS slope over a day-clustered (cases summed per day, G/(G-1) corrected) standard error.
- Size: unusual move -1.02 % (t -1.15, the cases of one day together: 117 days) per case over 3 bars, -0.120 of the coin's usual move (8.36 %); normal drift in its direction -0.44 %, total -1.46 %; 137 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.524 (not below 1), 137 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/096-03_rejection-times-volume-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/096-03_rejection-times-volume-decline_1d`
Measure: `measure.py`
