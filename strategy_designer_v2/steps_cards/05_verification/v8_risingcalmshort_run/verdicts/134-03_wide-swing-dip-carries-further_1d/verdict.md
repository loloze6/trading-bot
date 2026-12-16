---
plan: 134-03_wide-swing-dip-carries-further_1d
idea: 134-03_wide-swing-dip-carries-further
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1368 of 1368; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side 7-bar excess return over the coin's mean 7-bar return: 0.00541346; t of the weighted mean, deviations summed per day: 0.419209 (threshold: confirm: > 0 with t >= 2 on >= 30 independent cases and supporting check passes; reject: < 0 with t <= -2 on >= 30 independent cases)
- Supporting check: mean short-side excess, top third minus bottom third of |forecast|: 0.00757142, passed: True
- Counts: independent cases (days): 100, cases (coin grid bars): 175
- Decided by: The t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.419 (below 1), 100 cases (30 needed).
- Reading: Grid bars are positions 0,7,14,... of each window with the 7-bar return inside the window, the coin's mean is over all its grid returns in all windows, independent cases are the distinct days of the cases (the t uses per-day summed weighted deviations with a G/(G-1) factor), and the thirds are the floor(n/3) smallest and largest |forecast| cases, compared on unweighted means.
- Size: unusual move +0.29 % (t 0.35, the cases of one day together: 265 days) per case over 7 bars, 0.026 of the coin's usual move (14.20 %); normal drift in its direction -1.01 %, total -0.73 %; 370 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.419 (below 1), 100 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/134-03_wide-swing-dip-carries-further_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/134-03_wide-swing-dip-carries-further_1d`
Measure: `measure.py`
