---
plan: 102-03_absorbed-probe-below-range_1d
idea: 102-03_absorbed-probe-below-range
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (159 of 159; 90 % needed).
Evidence:
- Main measure: mean unusual 3-bar move per signal case: 0.00997996; t of the mean, cases of one day summed: 0.940744 (threshold: confirm: mean > 0 with t >= 2 (day-clustered) and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean unusual move (median forecast split): 0.0283177, passed: True
- Counts: cases (signal days): 64, distinct days of the cases: 52
- Decided by: Inconclusive rule: the t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.941 (below 1), 52 cases (30 needed).
- Reading: situation computed from prices as low below the min low of the 20 prior bars of the same window with close at or above it, long side = forecast > 0; active bars in a window's first 20 rows (no 20 prior bars) are left out of the agreement share; a case is a bet bar (forecast rise >= 2 from its low since the last bet) kept once per 3-bar grid cell of its window, the t clusters cases by UTC date (deviations summed per day), the 30-case minimum is applied to the number of cases, and the median split puts forecasts above the median in the upper half and the rest in the lower half.
- Size: unusual move +1.00 % (t 0.95, the cases of one day together: 52 days) per case over 3 bars, 0.110 of the coin's usual move (8.33 %); normal drift in its direction +0.28 %, total +1.28 %; 64 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.941 (below 1), 52 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/102-03_absorbed-probe-below-range_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/common/backtests/102-03_absorbed-probe-below-range_1d`
Measure: `measure.py`
