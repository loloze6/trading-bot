---
plan: 123-01_weakness-without-climax-continues_1d
idea: 123-01_weakness-without-climax-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (8523 of 8523; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean 10-bar short-side excess return over the coin's normal drift: 0.00564391; t of the weighted mean, cases of one day summed: 0.473018 (threshold: confirm: above 0 with t >= 2 and the check passing; reject: below 0 with t <= -2)
- Supporting check: lowest weighted mean with one window left out (must stay above 0): -0.00104368, passed: False
- Counts: independent grid cases with a non-zero forecast: 818, distinct days: 185
- Decided by: Inconclusive: t is between -2 and 2 (or cannot be computed). No effect (common/verdicts.md): t in the idea's direction +0.473 (below 1), 818 cases (30 needed).
- Reading: The situation is a 20-day fall, read as the raw component value above 0 (from closes when the raw value is missing), with the expected side short and the regime left out of the check; the drift is each coin's mean 10-bar return on the non-overlapping grid of all its windows, kept fixed when windows are left out; 'each window' in the supporting check is a window label (w1..wN) removed across all coins at once; the t clusters the weighted deviations by calendar day (UTC); the minimum counts lead to 'not observable'.
- Size: unusual move +0.46 % (t 0.65, the cases of one day together: 508 days) per case over 10 bars, 0.029 of the coin's usual move (17.95 %); normal drift in its direction -1.57 %, total -1.11 %; 938 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.473 (below 1), 818 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c1_run/plans/123-01_weakness-without-climax-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c1_run/backtests/123-01_weakness-without-climax-continues_1d`
Measure: `measure.py`
