---
plan: 133-02_lower-sweep-reclaim-reversal_4h
idea: 133-02_lower-sweep-reclaim-reversal
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 3-bar return of long sweep-and-reclaim bets over the coin's mean 3-bar return: -0.000953268; t of the mean, cases of one day summed: -1.50543 (threshold: confirm: mean > 0 with t >= 2 (day-clustered); reject: mean < 0 with t <= -2)
- Supporting check: mean excess return, larger-forecast half minus smaller-forecast half: 0.00032356, passed: True
- Counts: cases: 15381, distinct days: 2998
- Decided by: |t| < 2: the mean excess return cannot be told from 0. No effect (common/verdicts.md): t in the idea's direction -1.505 (below 1), 15381 cases (30 needed).
- Reading: A case is a holding-period bet (a rise of the long forecast of at least 2 points from its lowest level since the last bet, from 0 after a flat) on a bar where the sweep-and-reclaim situation holds, the first such bet in each 3-bar grid cell of its window; the coin's mean 3-bar return pools the non-overlapping grid returns of all its windows; the day-clustered t uses a D/(D-1) correction; the median split puts forecasts above the median in the larger half and the rest in the smaller half; the plan's 'fewer than 100 cases over at least 50 days' is applied as a minimum count giving 'not observable'.
- Size: unusual move -0.10 % (t -1.50, the cases of one day together: 2999 days) per case over 3 bars, -0.024 of the coin's usual move (3.81 %); normal drift in its direction +0.08 %, total -0.01 %; 15384 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.505 (below 1), 15381 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-02_lower-sweep-reclaim-reversal_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-02_lower-sweep-reclaim-reversal_4h`
Measure: `measure.py`
