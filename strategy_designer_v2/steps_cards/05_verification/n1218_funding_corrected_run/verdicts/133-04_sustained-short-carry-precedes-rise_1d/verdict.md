---
plan: 133-04_sustained-short-carry-precedes-rise_1d
idea: 133-04_sustained-short-carry-precedes-rise
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of demeaned 5-day forward return on forecast (pooled grid cases): -0.00013952; day-clustered t of the slope: -0.233938 (threshold: confirm t >= +2 with supporting check passing; reject t <= -2)
- Supporting check: mean demeaned 5-day return on cases with forecast >= +5 above 0: 0.00746696, passed: True
- Counts: grid cases with a recorded forecast: 4509, grid cases with forecast >= +5: 616, days of the grid cases: 427
- Decided by: The slope's t lies between -2 and +2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.234 (below 1), 427 cases (30 needed).
- Reading: Situation read as the graded shortfall (standardised 7-day minus standardised 90-day funding, from post_pipeline values, rebuilt from raw values where missing): long expected where funding is below usual and, by the plan's 'grows with the shortfall', short where above; grid cases are rows 0,5,10,... of each window with close[t+5] in the same window, the coin's mean 5-day return is the mean over its grid cases in all windows, the slope is OLS with intercept on the forecast and its t uses standard errors clustered by UTC day, and an unmet minimum count gives 'not observable'.
- Size: unusual move -0.47 % (t -1.22, the cases of one day together: 912 days) per case over 5 bars, -0.048 of the coin's usual move (11.73 %); normal drift in its direction +0.03 %, total -0.45 %; 1587 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.234 (below 1), 427 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-04_sustained-short-carry-precedes-rise_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-04_sustained-short-carry-precedes-rise_1d`
Measure: `measure.py`
