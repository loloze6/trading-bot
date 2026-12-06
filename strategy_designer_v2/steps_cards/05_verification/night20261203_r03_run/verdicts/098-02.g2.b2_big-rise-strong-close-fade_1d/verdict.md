---
plan: 098-02.g2.b2_big-rise-strong-close-fade_1d
idea: 098-02.g2.b2_big-rise-strong-close-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (356 of 356; 90 % needed).
Evidence:
- Main measure: mean 2-day return after signal minus coin's normal 2-day drift, short-signed: -0.000210515; t of the mean, cases clustered by day: -0.0528747 (threshold: confirm: mean > 0 with t >= 2 (and check < 0); reject: mean < 0 with t <= -2)
- Supporting check: mean 2-day return of case cells minus other rising calm cells: 0.0065209, passed: False
- Counts: independent case-days: 226, cases: 316, other rising calm cells: 1144
- Decided by: The t lies between -2 and 2 (or cannot be computed), which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.053 (below 1), 226 cases (30 needed).
- Reading: A case is the first short bet (forecast rise of >= 2 points on the short side) in each 2-bar grid cell, its return taken from that bet bar's close to 2 bars later, while the other rising calm cells are the non-case cells whose first bar is rising and calm with their return from the cell's first close; the day-clustered t uses a G/(G-1) correction and the minimum of 30 case-days is applied as 'not observable'.
- Size: unusual move -0.02 % (t -0.05, the cases of one day together: 226 days) per case over 2 bars, 0.006 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.30 %; 316 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.053 (below 1), 226 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/098-02.g2.b2_big-rise-strong-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/098-02.g2.b2_big-rise-strong-close-fade_1d`
Measure: `measure.py`
