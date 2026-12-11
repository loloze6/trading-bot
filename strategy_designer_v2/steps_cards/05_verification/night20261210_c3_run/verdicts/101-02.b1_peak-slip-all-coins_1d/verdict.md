---
plan: 101-02.b1_peak-slip-all-coins_1d
idea: 101-02.b1_peak-slip-all-coins
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3342 of 3342; 90 % needed).
Evidence:
- Main measure: slope of the day-5-to-20 excess return on the forecast (20-bar grid, rising calm bars): 0.000913588; OLS slope t, cases of the same day summed (clustered): 0.48376 (threshold: slope > 0 with t >= 2 confirms (with the supporting check); slope < 0 with t <= -2 rejects)
- Supporting check: mean excess return (days 5-20) on the third with the most negative forecast: -0.0382489, passed: True
- Counts: cases: 188, distinct days: 77
- Decided by: The slope's t lies between -2 and 2: inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.484 (below 1), 188 cases (30 needed).
- Reading: Situation = raw slip value below 0 (close below its 20-day closing high, recomputed from closes where not recorded) with a negative forecast; the coin's mean 15-bar return is taken on a non-overlapping 15-bar grid of all its windows; the regression includes an intercept and every rising-calm grid bar (forecast 0 included), with a day-clustered (CR1) t; the 'third' is the floor(n/3) cases with the lowest forecast; the plan's minimum of 40 cases on 20 days gives 'not observable' when not reached.
- Size: unusual move -1.50 % (t -0.69, the cases of one day together: 148 days) per case over 20 bars, -0.039 of the coin's usual move (26.01 %); normal drift in its direction -3.44 %, total -4.94 %; 213 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.484 (below 1), 188 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/101-02.b1_peak-slip-all-coins_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/101-02.b1_peak-slip-all-coins_1d`
Measure: `measure.py`
