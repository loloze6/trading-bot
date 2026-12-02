---
plan: 059-01.b1.b1.d1.b1.b2.d2_choppy-calm-rise-month-up_1d
idea: 059-01.b1.b1.d1.b1.b2.d2_choppy-calm-rise-month-up
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1733 of 1733; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 7-bar forward return (forecast > 0 cases): 0.00191057; t, cases of one day taken together: 0.120617 (threshold: above 0 with t >= 2 to confirm; below 0 with t <= -2 to reject (t with cases of one day taken together))
- Supporting check: mean excess return top third minus bottom third by forecast (Welch t -1.244): -0.0266321, passed: False
- Counts: cases: 240, distinct days: 109
- Decided by: The t of the forecast-weighted mean excess return lies between -2 and +2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.121 (below 1), 240 cases (30 needed).
- Reading: Thirds are floor(n/3) cases at each end after a stable sort by forecast; the coin's mean 7-bar return is over all grid bars of all its windows; the day-clustered t uses a D/(D-1) correction; the situation is a positive raw scaled week (7-bar price return where unrecorded) and a positive 30-bar price return (the detector's 'trending' decision on a window's first 30 bars), long side.
- Size: unusual move +1.52 % (t 1.54, the cases of one day together: 237 days) per case over 7 bars, 0.112 of the coin's usual move (12.91 %); normal drift in its direction +0.73 %, total +2.25 %; 343 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.121 (below 1), 240 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1.d1.b1.b2.d2_choppy-calm-rise-month-up_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/common/backtests/059-01.b1.b1.d1.b1.b2.d2_choppy-calm-rise-month-up_1d`
Measure: `measure.py`
