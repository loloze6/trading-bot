---
plan: 123-02_weakness-far-from-climax-continues_1d
idea: 123-02_weakness-far-from-climax-continues
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (8269 of 8269; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short excess 10-bar gain (minus coin's mean 10-bar return, sign flipped): 0.00259466; t of weighted mean, cases summed per day: 0.205286 (threshold: confirm t >= 2 with supporting difference > 0; reject t <= -2; t by day-summed cases)
- Supporting check: mean short excess gain, |forecast| above median minus below: -0.00152645, passed: False
- Counts: independent grid cases: 795, windows with cases: 27, days with cases: 184
- Decided by: t is between -2 and 2.
- Reading: Situation = 20-day fall (raw component > 0, and 20-bar price return < 0 where computable inside the window) on short side; 'independent grid cases' read as the number of grid cases with forecast < 0 and a full 10-bar return inside the window; windows counted as distinct window labels with cases; supporting halves are plain means of cases strictly above/below the median |forecast|, cases at the median left out; coin mean 10-bar return from all its grid bars over all windows.
- Size: unusual move +0.63 % (t 0.91, the cases of one day together: 490 days) per case over 10 bars, 0.034 of the coin's usual move (18.01 %); normal drift in its direction -1.71 %, total -1.07 %; 940 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +0.205 (below 1), 27 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/123-02_weakness-far-from-climax-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/123-02_weakness-far-from-climax-continues_1d`
Measure: `measure.py`
