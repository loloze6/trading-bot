---
plan: 061-01.d2.g1_rising-calm-down-day-continuation_1d
idea: 061-01.d2.g1_rising-calm-down-day-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1876 of 1876; 90 % needed).
Evidence:
- Main measure: t of the clustered OLS slope of 5-bar excess return on forecast: 0.000688558; day-clustered OLS t of the slope: 1.20596 (threshold: confirm: t >= 2 with supporting check passing; reject: t <= -2)
- Supporting check: mean short-direction excess 5-bar return on grid bars with forecast <= -10: 0.00813118, passed: True
- Counts: grid cases with forecast < 0: 363, distinct days among them: 180, grid cases with forecast <= 0 (regression sample): 768, grid cases with forecast <= -10: 257
- Decided by: The slope's t is between -2 and 2 (inconclusive rule).
- Reading: Grid bars are positions 0,5,10,... of each window with a full 5-bar forward return; in-regime means regime_trend 'rising' and regime_agitation 'calm'; the drift is the coin's mean 5-bar return over all its windows' grid bars; the slope's t uses a day-clustered sandwich error with the usual G/(G-1)*(N-1)/(N-K) correction; a supporting check with no case counts as failed.
- Size: unusual move +0.41 % (t 0.87, the cases of one day together: 441 days) per case over 5 bars, 0.029 of the coin's usual move (11.88 %); normal drift in its direction -0.88 %, total -0.47 %; 756 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.206 (not below 1), 257 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/061-01.d2.g1_rising-calm-down-day-continuation_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/061-01.d2.g1_rising-calm-down-day-continuation_1d`
Measure: `measure.py`
