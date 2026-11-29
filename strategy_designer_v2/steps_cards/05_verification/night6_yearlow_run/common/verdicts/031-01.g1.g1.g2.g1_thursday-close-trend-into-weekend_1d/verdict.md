---
plan: 031-01.g1.g1.g2.g1_thursday-close-trend-into-weekend_1d
idea: 031-01.g1.g1.g2.g1_thursday-close-trend-into-weekend
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of the 2-bar forward return minus the coin's mean 2-bar return, regressed on the forecast, on Thursday-close bars: 0.000453047; t of the OLS slope, clustered by Thursday date: 1.97844 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; over at least 100 distinct Thursdays)
- Supporting check: none
- Counts: distinct Thursdays: 548, cases (coin-Thursdays): 7834
- Decided by: The slope's t lies between -2 and 2, which neither confirms nor rejects (the plan's inconclusive rule).
- Reading: A Thursday-close bar is a bar whose next daily bar starts on a Friday (UTC); the expected side is the sign of the recorded 14-bar return (recomputed from closes where not recorded); the coin's mean 2-bar return is taken on the non-overlapping grid of all its windows; every Thursday-close bar with a recorded forecast (zero included) and an in-window 2-bar return is a case; the t is an OLS slope t with standard errors clustered by Thursday date (small-sample correction G/(G-1)*(N-1)/(N-2)); fewer than 100 distinct Thursdays gives 'not observable'.
- Size: unusual move +0.51 % (t 2.08, the cases of one day together: 548 days) per case over 2 bars, 0.068 of the coin's usual move (7.64 %); normal drift in its direction +0.00 %, total +0.52 %; 6713 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.978 (not below 1), 7834 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g1.g2.g1_thursday-close-trend-into-weekend_1d.md`
Record: `steps_cards/04_backtest/night6_yearlow_run/common/backtests/031-01.g1.g1.g2.g1_thursday-close-trend-into-weekend_1d`
Measure: `measure.py`
