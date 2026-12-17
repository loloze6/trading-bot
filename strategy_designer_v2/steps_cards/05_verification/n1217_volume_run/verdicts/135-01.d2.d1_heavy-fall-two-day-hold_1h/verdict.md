---
plan: 135-01.d2.d1_heavy-fall-two-day-hold_1h
idea: 135-01.d2.d1_heavy-fall-two-day-hold
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (25995 of 25995; 90 % needed).
Evidence:
- Main measure: mean unusual 48-bar move of long bets (return minus normal 48-bar drift): 0.0061113; t of the mean, cases of one day together: 1.49691 (threshold: confirm: mean > 0 with t >= 2 over >= 30 case-days and supporting check passes; reject: mean < 0 with t <= -2 over >= 30 case-days)
- Supporting check: mean unusual move, forecast above median minus below median: 0.00519056, passed: True
- Counts: case-days: 432, cases: 961
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive.
- Reading: Situation = raw component below 0 (last 24h down; 24-bar close return when the raw value is missing) on the long side; cases are the bets of the recorded forecast (rise >= 2 from its lowest positive level since the last bet, from 0 after a flat), first bet per 48-bar grid cell of each window, without any extra regime filter; normal drift = mean of non-overlapping 48-bar returns (positions 0, 48, ...) of all the coin's windows; day-clustered t with D/(D-1) correction; supporting check compares cases strictly above vs strictly below the median signal-bar forecast.
- Size: unusual move +0.61 % (t 1.50, the cases of one day together: 432 days) per case over 48 bars, 0.078 of the coin's usual move (7.27 %); normal drift in its direction +0.19 %, total +0.80 %; 961 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.497 (not below 1), 432 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/135-01.d2.d1_heavy-fall-two-day-hold_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01.d2.d1_heavy-fall-two-day-hold_1h`
Measure: `measure.py`
