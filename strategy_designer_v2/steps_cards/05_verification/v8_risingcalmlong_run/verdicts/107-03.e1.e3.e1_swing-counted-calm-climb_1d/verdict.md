---
plan: 107-03.e1.e3.e1_swing-counted-calm-climb_1d
idea: 107-03.e1.e3.e1_swing-counted-calm-climb
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1982 of 1982; 90 % needed).
Evidence:
- Main measure: t of the forecast's coefficient in a pooled regression of 5-bar excess return on forecast and 20-day % return: 0.00199863; t of forecast coefficient, day-clustered errors: 1.37595 (threshold: confirm: coefficient > 0 with t >= 2 and supporting check passes; reject: coefficient < 0 with t <= -2)
- Supporting check: book Sharpe minus holding Sharpe on rising-calm coin-days: 0.590113, passed: True
- Counts: independent grid cases: 335, distinct days: 180
- Decided by: Inconclusive: the forecast's t lies between -2 and 2 (or could not be computed).
- Reading: Situation check uses the raw component value > 0 with forecast > 0 (regime left to the regime columns); the 20-day percent return is close[t]/close[t-20]-1 inside the window, so grid cases in a window's first 20 bars are dropped; the coin's mean 5-bar return is over its non-overlapping 5-bar grid of all windows; day clusters use CR1 small-sample correction; the book's regime-day return is postRebalance_total_value[t+1]/postRebalance_total_value[t]-1 on rising-calm coin-days; the plan's 'fewer cases is inconclusive' minimum is reported as 'not observable'.
- Size: unusual move +0.77 % (t 0.96, the cases of one day together: 249 days) per case over 5 bars, 0.056 of the coin's usual move (11.88 %); normal drift in its direction +0.94 %, total +1.70 %; 353 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.376 (not below 1), 335 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-03.e1.e3.e1_swing-counted-calm-climb_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-03.e1.e3.e1_swing-counted-calm-climb_1d`
Measure: `measure.py`
