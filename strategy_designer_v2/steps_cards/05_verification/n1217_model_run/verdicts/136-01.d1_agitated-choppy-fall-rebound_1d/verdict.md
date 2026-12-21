---
plan: 136-01.d1_agitated-choppy-fall-rebound_1d
idea: 136-01.d1_agitated-choppy-fall-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (943 of 943; 90 % needed).
Evidence:
- Main measure: mean excess 2-day return of the cases (coin return minus its mean 2-day return over all windows): 0.00832412; t of the mean, cases of one day summed (day-clustered): 1.91247 (threshold: confirm: mean > 0 with t >= 2 over at least 30 independent days and slope check passed; reject: mean < 0 with t <= -2 over at least 30 independent days)
- Supporting check: slope of excess 2-day return on forecast at signal bar (day-clustered t >= 1, slope > 0): 0.000554798, passed: False
- Counts: independent days: 380, cases: 538
- Decided by: The main t lies between -2 and 2: neither confirm nor reject.
- Reading: Cases are long bets (forecast rising at least 2 points from its lowest level since the last bet, reset at 0) on bars whose regime_trend is choppy and regime_agitation agitated, the first per 2-bar grid cell from each window's first row, needing the close 2 bars later in the same window; the drift is the coin's mean 2-day return on the non-overlapping grid of all its windows; the day-clustered t's use a D/(D-1) correction; independent days are distinct UTC dates of the signal bars.
- Size: unusual move +0.83 % (t 1.91, the cases of one day together: 380 days) per case over 2 bars, 0.114 of the coin's usual move (7.36 %); normal drift in its direction +0.30 %, total +1.14 %; 538 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.912 (not below 1), 538 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.d1_agitated-choppy-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.d1_agitated-choppy-fall-rebound_1d`
Measure: `measure.py`
