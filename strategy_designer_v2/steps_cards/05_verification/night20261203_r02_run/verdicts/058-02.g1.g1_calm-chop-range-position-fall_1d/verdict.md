---
plan: 058-02.g1.g1_calm-chop-range-position-fall_1d
idea: 058-02.g1.g1_calm-chop-range-position-fall
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1240 of 1240; 90 % needed).
Evidence:
- Main measure: weighted mean 5-bar short gain net of normal drift: 0.00320195; t of weighted mean, cases summed per day: 0.46103 (threshold: confirm: > 0 with t >= 2 (and check passes); reject: < 0 with t <= -2)
- Supporting check: deeper minus shallower weighted short gain > 0: 0.0099174, passed: True
- Counts: days with cases: 143, cases: 239
- Decided by: The t of the weighted mean short gain net of drift lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.461 (below 1), 143 cases (30 needed).
- Reading: Situation is the raw range position below the middle (< 0) with a short forecast; cases are bars on each window's non-overlapping 5-bar grid (positions 0,5,10,...) with a non-zero forecast, a full 5-bar return inside the window and a choppy calm regime per the record's regime columns; drift is the coin's mean 5-bar return on that grid over all its windows; t uses per-day summed weighted deviations; 'deeper' is |forecast| strictly above the cases' median; fewer than 30 days gives not observable.
- Size: unusual move +0.57 % (t 0.74, the cases of one day together: 199 days) per case over 5 bars, 0.061 of the coin's usual move (11.05 %); normal drift in its direction -0.33 %, total +0.24 %; 276 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.461 (below 1), 143 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/058-02.g1.g1_calm-chop-range-position-fall_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/058-02.g1.g1_calm-chop-range-position-fall_1d`
Measure: `measure.py`
