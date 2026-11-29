---
plan: 093-01_choppy-near-high-continuation-rise_1d
idea: 093-01_choppy-near-high-continuation-rise
fit: exact
status: inconclusive
---
Situation check: 93 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of 5-day excess return on forecast, pooled: 0.00323806; OLS slope t, clustered by day: 1.51552 (threshold: confirm: slope > 0 with t >= 2 and supporting check > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean position gain in profile minus position x coin mean daily return: 0.000111674, passed: True
- Counts: grid cases in the profile: 1140, distinct days: 408
- Decided by: Inconclusive: the slope's t lies between -2 and 2.
- Reading: The profile is taken as the bars where dist_high is recorded (the 'unknown' regime that carries the strategy), the expected side as the sign of the rebuilt (standardised distance + 10) / 2, the drift as the coin's mean 5-bar grid return over all its windows, and the slope's t as a day-clustered OLS t.
- Size: unusual move +0.54 % (t 1.15, the cases of one day together: 727 days) per case over 5 bars, 0.038 of the coin's usual move (12.57 %); normal drift in its direction +0.10 %, total +0.64 %; 1073 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.516 (not below 1), 1140 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_lowrebound_run/plans/093-01_choppy-near-high-continuation-rise_1d.md`
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/093-01_choppy-near-high-continuation-rise_1d`
Measure: `measure.py`
