---
plan: 133-02_down-day-volume-weight-fall_1d
idea: 133-02_down-day-volume-weight-fall
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1541 of 1541; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side 3-bar excess return over coin drift: 0.00435801; t of the weighted mean, cases of one day summed: 1.31755 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; else inconclusive; at least 100 independent cases)
- Supporting check: none
- Counts: independent cases: 504, days: 313
- Decided by: The t lies between -2 and +2 (inconclusive rule).
- Reading: The situation is a positive raw 10-day log down/up volume skew (recomputed from closes and volumes where unrecorded) with a short forecast; cases are grid bars (positions 0,3,6,... of each window) with regime_trend 'rising', regime_agitation 'calm', forecast < 0 and a 3-bar forward return inside the window; the coin's mean is the mean of its 3-bar returns on the same grid over all its windows; the t is cluster-by-day: weighted deviations w*(x-m) summed per UTC day, se = sqrt(D/(D-1) * sum of squared day sums) / sum of weights.
- Size: unusual move +0.52 % (t 1.76, the cases of one day together: 345 days) per case over 3 bars, 0.070 of the coin's usual move (8.91 %); normal drift in its direction -0.43 %, total +0.09 %; 427 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.318 (not below 1), 504 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-02_down-day-volume-weight-fall_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-02_down-day-volume-weight-fall_1d`
Measure: `measure.py`
