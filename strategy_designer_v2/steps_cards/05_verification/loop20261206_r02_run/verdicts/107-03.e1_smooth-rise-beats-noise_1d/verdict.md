---
plan: 107-03.e1_smooth-rise-beats-noise_1d
idea: 107-03.e1_smooth-rise-beats-noise
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1914 of 1914; 90 % needed).
Evidence:
- Main measure: OLS slope of next 5-day return minus coin's mean 5-day return on the forecast (rising-calm grid bars): 0.00157217; OLS slope t, day-clustered: 1.78494 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: book Sharpe minus holding Sharpe on rising-calm days: 0.358616, passed: True
- Counts: grid cases on rising-calm bars with a forecast above 0: 375, grid cases on rising-calm bars: 610, days of the grid cases: 269
- Decided by: The slope's t is between -2 and 2.
- Reading: The regression uses every rising-calm grid bar (forecast 0 included) with the coin's mean taken over all its grid returns, the t sums the score terms per UTC day (cluster-robust with a G/(G-1) factor), the book's regime-day return is postRebalance_total_value from that close to the next, and a missing minimum count gives 'not observable' as the workflow requires.
- Size: unusual move -0.24 % (t -0.30, the cases of one day together: 258 days) per case over 5 bars, -0.027 of the coin's usual move (11.92 %); normal drift in its direction +0.88 %, total +0.64 %; 354 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.785 (not below 1), 269 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-03.e1_smooth-rise-beats-noise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/backtests/107-03.e1_smooth-rise-beats-noise_1d`
Measure: `measure.py`
