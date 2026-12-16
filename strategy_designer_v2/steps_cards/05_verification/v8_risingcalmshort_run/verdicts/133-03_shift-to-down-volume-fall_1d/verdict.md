---
plan: 133-03_shift-to-down-volume-fall_1d
idea: 133-03_shift-to-down-volume-fall
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1587 of 1587; 90 % needed).
Evidence:
- Main measure: mean position-weighted 2-bar excess gain of the short (grid bars, rising calm, forecast < 0): 0.00228866; t of the mean, cases of one day summed: 0.874402 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 30 independent cases)
- Supporting check: none
- Counts: independent cases (grid bars in the regime with a short forecast): 790, days the cases fall on: 452
- Decided by: With at least 30 cases, -2 < t < 2 (or the sign and t disagree), so neither the confirm nor the reject rule is met. No effect (common/verdicts.md): t in the idea's direction +0.874 (below 1), 452 cases (30 needed).
- Reading: The situation is the component's raw value (down-day volume share of the last 5 bars minus that of the 20 before) above 0 with a short forecast, recomputed from the window's prices only where the raw value is not recorded; the main measure is the plain mean of (-forecast/10) x -(2-bar return - coin's mean 2-bar grid return over all its windows) on grid bars with regime_trend 'rising', regime_agitation 'calm' and forecast < 0, its t taken with the deviations summed per UTC day of the bar's timestamp; fewer than 30 cases is 'not observable'.
- Size: unusual move -0.02 % (t -0.07, the cases of one day together: 436 days) per case over 2 bars, -0.001 of the coin's usual move (7.30 %); normal drift in its direction -0.28 %, total -0.29 %; 606 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.874 (below 1), 452 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/133-03_shift-to-down-volume-fall_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/133-03_shift-to-down-volume-fall_1d`
Measure: `measure.py`
