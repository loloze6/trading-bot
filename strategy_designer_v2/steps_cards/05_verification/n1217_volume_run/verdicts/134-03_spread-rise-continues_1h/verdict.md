---
plan: 134-03_spread-rise-continues_1h
idea: 134-03_spread-rise-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 48-bar excess return over holding on grid bars with forecast > 0: 0.000334275; t, cases of one day summed: 0.162292 (threshold: confirm: mean excess > 0 with t >= 2 and slope > 0; reject: mean excess < 0 with t <= -2; minimum 100 grid cases over all coins)
- Supporting check: slope of excess return on forecast > 0: 0.000340585, passed: True
- Counts: grid cases: 5846, days of the cases: 1649
- Decided by: The t of the mean excess return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.162 (below 1), 1649 cases (30 needed).
- Reading: The situation is rebuilt per window from row positions (24-bar return from the recorded rise value, else from closes; top-2 share of the last 24 volumes), active bars where it cannot be computed (first 23 bars of a window) are left out of the agreement; the coin's holding mean is the mean 48-bar return on the same non-overlapping grid of all its windows; the day-clustered t uses the summed deviations per UTC day of the case bar, with no small-sample correction; the slope is ordinary least squares of excess return on forecast.
- Size: unusual move -0.17 % (t -1.24, the cases of one day together: 2729 days) per case over 48 bars, -0.018 of the coin's usual move (8.19 %); normal drift in its direction +0.31 %, total +0.14 %; 13231 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.162 (below 1), 1649 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/134-03_spread-rise-continues_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/134-03_spread-rise-continues_1h`
Measure: `measure.py`
