---
plan: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d
idea: 103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (941 of 941; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 2-bar return (in-regime, forecast > 0): 0.0145066; t of the weighted mean, one deviation per day: 2.58081 (threshold: confirm: > 0 with t >= 2 and Spearman > 0; reject: < 0 with t <= -2; fewer than 30 distinct days: not observable)
- Supporting check: Spearman(forecast, excess 2-bar return) > 0: 0.0759305, passed: True
- Counts: distinct days carrying cases: 309, cases: 482
- Decided by: The forecast-weighted mean excess 2-bar return is above 0 with t >= 2 and the rank correlation is above 0.
- Reading: Situation = raw component (P over its prior-60 mean, minus 1) > 0 with forecast > 0, raw recomputed from prices only where unrecorded; in-regime = regime_trend 'choppy' and regime_agitation 'calm'; the coin's mean 2-bar return is taken over the same non-overlapping grid of all its windows; the t is the weighted mean over a day-clustered standard error (per-case deviations w*(x - mean) summed per UTC day).
- Size: unusual move +0.52 % (t 1.48, the cases of one day together: 420 days) per case over 2 bars, 0.068 of the coin's usual move (7.02 %); normal drift in its direction +0.18 %, total +0.70 %; 615 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.01502 on the check half (2022 onward) against +0.01451 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.e1.e1.d1_unusually-wide-low-close-lift_1d`
Measure: `measure.py`
