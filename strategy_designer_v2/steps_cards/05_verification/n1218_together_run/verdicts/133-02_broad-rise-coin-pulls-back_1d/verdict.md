---
plan: 133-02_broad-rise-coin-pulls-back_1d
idea: 133-02_broad-rise-coin-pulls-back
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual move per short case over 5 bars (short direction, drift removed): -0.000279434; t of the mean, cases of one day summed: -0.0659186 (threshold: confirm: mean > 0 with day-clustered t >= 2 and the check passing; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, upper minus lower half of |forecast|: -0.0157163, passed: False
- Counts: cases: 3625, distinct days with cases: 798
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.066 (below 1), 798 cases (30 needed).
- Reading: Situation from the recorded raw values of rise_3d (>0) and breadth_3d (centred up-share >0, i.e. share >0.5), recomputed from closes and other_close_k (3 bars back, same window, share over the other coins with both closes present) where not recorded; a case is the first bar of each 5-bar grid cell (from each window's first row) where the short forecast rises by at least the 2-point band from its lowest level since its last bet (from 0 after flat or a side change); drift is the coin's mean 5-bar return on the 0,5,10,... grid of all its windows; t uses the cases' deviations from the mean summed per UTC day of the signal (cluster standard error with G/(G-1)); the supporting split puts |forecast| > median in the upper half and the rest in the lower half; the plan's minimums (100 cases, 60 days) unmet give 'not observable' as the workflow requires.
- Size: unusual move -0.03 % (t -0.07, the cases of one day together: 798 days) per case over 5 bars, 0.003 of the coin's usual move (12.20 %); normal drift in its direction -0.72 %, total -0.74 %; 3625 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.066 (below 1), 798 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-02_broad-rise-coin-pulls-back_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-02_broad-rise-coin-pulls-back_1d`
Measure: `measure.py`
