---
plan: 122-02_floor-break-small-swings_1d
idea: 122-02_floor-break-small-swings
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (78 of 78; 90 % needed).
Evidence:
- Main measure: mean 5-day return, break cases minus other rising calm grid bars (before costs): -0.00783596; Welch t: -0.733524 (threshold: confirm at Welch t <= -2 with slope < 0; reject at Welch t >= +2; otherwise inconclusive)
- Supporting check: slope of 5-day return on |post_pipeline_value| across break cases: -0.000178444, passed: True
- Counts: break cases: 56, other rising calm grid bars: 640
- Decided by: The Welch t lies between -2 and +2 (plan's inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.734 (below 1), 56 cases (30 needed).
- Reading: A break case is a grid cell (non-overlapping 5-bar grid from each window's first row) holding a short bet (a rise of the short forecast of at least 2 points), its return taken from the first bet bar's close over 5 bars with that bar in rising calm, the other group is the rising-calm grid bars whose cell holds no bet, and the situation check leaves out each window's first 20 bars where the prior 20-bar low cannot be computed from the record; the plan's 'fewer than 30 break cases' minimum is applied as not observable.
- Size: unusual move +0.17 % (t 0.17, the cases of one day together: 44 days) per case over 5 bars, 0.011 of the coin's usual move (11.52 %); normal drift in its direction -0.77 %, total -0.60 %; 56 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.734 (below 1), 56 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/122-02_floor-break-small-swings_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/122-02_floor-break-small-swings_1d`
Measure: `measure.py`
