---
plan: 133-05.g3.d3_outsized-rise-in-uptrend_1d
idea: 133-05.g3.d3_outsized-rise-in-uptrend
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 5-day forward return minus the coin's mean 5-day return on the forecast: 0.00136825; OLS slope t, clustered by day: 1.95056 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2)
- Supporting check: none
- Counts: grid cases in the regime: 2726, grid cases with a forecast above 0: 1516, days with grid cases in the regime: 597
- Decided by: Inconclusive rule: t lies between -2 and 2.
- Reading: Situation = 20-day return inside the window > 0 (the regime column where the 20 bars before are not recorded) and an up day (raw component > 0, else the day's return); 'active regime' = the detector's regime column equal to 'trending'; the coin's mean 5-day return is over all its non-overlapping grid cases in all windows; t is an OLS slope t with standard errors clustered by calendar day (CR1); the plan's minimum counts give 'not observable'.
- Size: unusual move +0.48 % (t 1.22, the cases of one day together: 1331 days) per case over 5 bars, 0.034 of the coin's usual move (12.14 %); normal drift in its direction +0.82 %, total +1.30 %; 3058 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.951 (not below 1), 597 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3_outsized-rise-in-uptrend_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3_outsized-rise-in-uptrend_1d`
Measure: `measure.py`
