---
plan: 097-02_range-widening-precedes-decline_1d
idea: 097-02_range-widening-precedes-decline
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1366 of 1366; 90 % needed).
Evidence:
- Main measure: mean of size-weighted short-direction 5-bar excess return (rising calm, forecast < 0): -0.00475966; t of the mean, deviations summed per day: -0.476303 (threshold: confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2; at least 30 days of cases)
- Supporting check: short-direction excess return, larger half of |forecast| minus smaller half: -0.0153408, passed: False
- Counts: days of cases: 153, cases: 263
- Decided by: The t lies strictly between -2 and 2 (or its sign disagrees with the mean), so neither confirm nor reject is met. No effect (common/verdicts.md): t in the idea's direction -0.476 (below 1), 153 cases (30 needed).
- Reading: The main measure is the plain mean of (-forecast/10) x short-direction excess return per case (the plan says 'the mean of these values'), the drift is each coin's mean 5-bar return on the non-overlapping grid of all its windows, the day-clustered t uses a G/(G-1) correction, the halves split at the median of |forecast| (above vs at-or-below) with unweighted means, and the situation check counts an active bar as agreeing when its raw expansion is above 0 and its forecast is negative (raw recomputed from prices where not recorded).
- Size: unusual move -1.40 % (t -1.48, the cases of one day together: 174 days) per case over 5 bars, -0.108 of the coin's usual move (11.09 %); normal drift in its direction -0.74 %, total -2.15 %; 216 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.476 (below 1), 153 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/097-02_range-widening-precedes-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/097-02_range-widening-precedes-decline_1d`
Measure: `measure.py`
