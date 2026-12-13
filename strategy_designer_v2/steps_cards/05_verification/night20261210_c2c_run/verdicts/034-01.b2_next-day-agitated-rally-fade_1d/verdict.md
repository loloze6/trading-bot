---
plan: 034-01.b2_next-day-agitated-rally-fade_1d
idea: 034-01.b2_next-day-agitated-rally-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1298 of 1298; 90 % needed).
Evidence:
- Main measure: mean short gain before costs against holding: (-forecast/10) x next-day excess return x (-1): 0.000622408; t of the mean, cases summed per day: 0.190006 (threshold: confirm: > 0 with t >= 2 and Spearman > 0; reject: < 0 with t <= -2)
- Supporting check: Spearman(|forecast|, next-day excess decline): 0.0341097, passed: True
- Counts: cases: 1292, distinct days: 541
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.190 (below 1), 1292 cases (30 needed).
- Reading: Cases are the bars with forecast < 0 that lie in the header's falling agitated regime (regime_trend == 'falling' and regime_agitation == 'agitated') and have a next close in the same window, the coin's mean daily return is pooled over all its windows, and the t is the mean over the day-clustered standard error sqrt(sum over days of (summed deviations)^2) / N.
- Size: unusual move +0.01 % (t 0.04, the cases of one day together: 409 days) per case over 1 bars, 0.001 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.10 %; 860 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.190 (below 1), 1292 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/034-01.b2_next-day-agitated-rally-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/034-01.b2_next-day-agitated-rally-fade_1d`
Measure: `measure.py`
