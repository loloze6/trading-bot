---
plan: 058-01.g2.g1.g1.d1.d3_wide-range-small-gain-fade_1d
idea: 058-01.g2.g1.g1.d1.d3_wide-range-small-gain-fade
fit: adapted
status: no effect
---
Situation check: 97 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (656 of 656; 90 % needed).
Evidence:
- Main measure: mean next-day short-side excess return per case (vs coin's all-window mean): 0.000152915; t of the mean, same-day cases summed: 0.0556297 (threshold: confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2)
- Supporting check: top-half minus bottom-half |forecast| mean excess return: 0.00463195, passed: True
- Counts: case days: 311, cases: 650
- Decided by: The main t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.056 (below 1), 311 cases (30 needed).
- Reading: Cases are forecast<0 bars that are also falling-agitated in the record's regime columns (the plan's Regime line), the coin's mean is over all next-day returns of all its windows, the t uses per-day summed deviations while the reported mean is per case, the top half of |forecast| is cases strictly above the median |forecast| (the rest is the bottom half), and the plan's '<40 case days' is applied as a minimum count giving 'not observable'.
- Size: unusual move +0.02 % (t 0.06, the cases of one day together: 311 days) per case over 1 bars, 0.005 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.09 %; 650 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.056 (below 1), 311 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/058-01.g2.g1.g1.d1.d3_wide-range-small-gain-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/058-01.g2.g1.g1.d1.d3_wide-range-small-gain-fade_1d`
Measure: `measure.py`
