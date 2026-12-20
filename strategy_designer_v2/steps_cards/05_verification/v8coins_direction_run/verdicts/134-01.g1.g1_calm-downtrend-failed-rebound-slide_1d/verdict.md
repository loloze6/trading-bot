---
plan: 134-01.g1.g1_calm-downtrend-failed-rebound-slide_1d
idea: 134-01.g1.g1_calm-downtrend-failed-rebound-slide
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return on slide value (day-clustered t): 0.00321242; slope t, cases summed per day: 0.389618 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2; minimum 30 cases on 30 distinct days)
- Supporting check: mean short-side 10-bar excess return on cases with forecast < -2: 0.0429666, passed: True
- Counts: cases: 140, distinct days: 75, bet cases (forecast < -2): 76
- Decided by: The slope's t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.390 (below 1), 76 cases (30 needed).
- Reading: The sharp fall is recomputed from closes as the 1-bar return two bars back over the 20-bar std of daily returns, accepted under any of the usual std conventions (window ending at the fall day, at the bar, or the day before the fall; ddof 0 or 1), active bars without enough in-window history are left out of the agreement; cases are bars with regime 'trending', regime_trend 'falling' and regime_agitation 'calm' that have a slide value and an in-window 10-bar forward return, spaced per coin by at least 10 days in timestamp; the coin's mean 10-bar return uses the non-overlapping grid 0,10,20,... of every window; the slope's t is cluster-robust by UTC day with a G/(G-1) correction; the supporting check uses the kept cases with forecast < -2 and fails if there are none.
- Size: unusual move +4.48 % (t 2.49, the cases of one day together: 48 days) per case over 10 bars, 0.300 of the coin's usual move (16.61 %); normal drift in its direction -0.57 %, total +3.91 %; 85 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.390 (below 1), 76 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.g1_calm-downtrend-failed-rebound-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.g1_calm-downtrend-failed-rebound-slide_1d`
Measure: `measure.py`
