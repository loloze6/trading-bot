---
plan: 123-02.b1_calm-bear-weakness-continues_1d
idea: 123-02.b1_calm-bear-weakness-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (4387 of 4387; 90 % needed).
Evidence:
- Main measure: slope of the 10-bar short-side excess return on |forecast|: 0.001469; day-clustered t of the OLS slope: 0.776162 (threshold: confirm: slope > 0 with day-clustered t >= 2 and weighted mean > 0; reject: slope < 0 with t <= -2)
- Supporting check: |forecast|-weighted mean short-side excess return > 0: 0.00912759, passed: True
- Counts: cases: 420, distinct days: 142
- Decided by: Inconclusive: the slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.776 (below 1), 420 cases (30 needed).
- Reading: Situation = a recorded (or price-recomputed) 20-day return below 0 with a negative forecast; the coin's mean 10-bar return is taken on the non-overlapping grid (positions 0,10,20,...) of all its windows pooled; the slope is OLS with intercept and its t uses a day-clustered standard error (per-day sums of x-deviation times residual, G/(G-1) correction); a day is the UTC date of the case bar; below the plan's minimum counts the status is 'not observable' as the workflow prescribes.
- Size: unusual move +0.33 % (t 0.37, the cases of one day together: 327 days) per case over 10 bars, 0.023 of the coin's usual move (16.93 %); normal drift in its direction -1.39 %, total -1.06 %; 534 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.776 (below 1), 420 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/123-02.b1_calm-bear-weakness-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/123-02.b1_calm-bear-weakness-continues_1d`
Measure: `measure.py`
