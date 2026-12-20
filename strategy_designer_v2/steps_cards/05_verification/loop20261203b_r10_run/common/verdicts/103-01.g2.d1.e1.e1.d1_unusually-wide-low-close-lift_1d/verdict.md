---
plan: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d
idea: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2267 of 2267; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 2-bar return (in-regime, forecast > 0): 0.0126835; t of the weighted mean, one deviation per day: 2.52628 (threshold: confirm: > 0 with t >= 2 and Spearman > 0; reject: < 0 with t <= -2; fewer than 30 distinct days: not observable)
- Supporting check: Spearman(forecast, excess 2-bar return) > 0: 0.0948913, passed: True
- Counts: distinct days carrying cases: 476, cases: 1165
- Decided by: The forecast-weighted mean excess 2-bar return is above 0 with t >= 2 and the rank correlation is above 0.
- Reading: Situation = raw component (P over its prior-60 mean, minus 1) > 0 with forecast > 0, raw recomputed from prices only where unrecorded; in-regime = regime_trend 'choppy' and regime_agitation 'calm'; the coin's mean 2-bar return is taken over the same non-overlapping grid of all its windows; the t is the weighted mean over a day-clustered standard error (per-case deviations w*(x - mean) summed per UTC day).
- Size: unusual move +0.33 % (t 1.10, the cases of one day together: 676 days) per case over 2 bars, 0.041 of the coin's usual move (7.29 %); normal drift in its direction +0.20 %, total +0.53 %; 1435 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/common/backtests/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d`
Measure: `measure.py`
