---
plan: 114-03.g2_young-decline-bounce-continues_1d
idea: 114-03.g2_young-decline-bounce-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (11053 of 11053; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess forward return on forecast (falling regime, 10-bar grid): 0.00137616; OLS slope t: 1.26958 (threshold: confirm: slope > 0 with t >= 2 and supporting slope > 0; reject: slope < 0 with t <= -2)
- Supporting check: slope of excess forward return on fall_age post_pipeline_value: 0.0012159, passed: True
- Counts: grid cases: 1059, distinct days: 236
- Decided by: The main slope's t lies between -2 and 2.
- Reading: The situation is graded, so a bar counts as the situation on its side when the close has been at least 20 bars under the 200-day mean (raw fall_age <= -20) and the forecast's sign equals the sign of the graded score (rise10 + fall_age + offset values after transforms)/3, a positive score being the long side; the grid is positions 0,10,20,... of each window, the drift is each coin's mean 10-bar grid return over all its windows, slopes are pooled OLS over all coins, and a minimum count not reached gives 'not observable'.
- Size: unusual move +0.79 % (t 1.26, the cases of one day together: 577 days) per case over 10 bars, 0.037 of the coin's usual move (16.48 %); normal drift in its direction -0.15 %, total +0.64 %; 994 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.270 (not below 1), 1059 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g2_young-decline-bounce-continues_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g2_young-decline-bounce-continues_1d`
Measure: `measure.py`
