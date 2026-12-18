---
plan: 134-01.g1.b1.g1.d1.d2_fresh-slide-falls-further_1d
idea: 134-01.g1.b1.g1.d1.d2_fresh-slide-falls-further
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: mean short-direction 20-bar excess move per case (cases of one day pooled), before costs: 0.0599888; t of the mean, cases of one day pooled: 1.99998 (threshold: confirm: mean > 0 with t >= 2 over at least 30 cases and slope > 0; reject: mean < 0 with t <= -2 over at least 30 cases)
- Supporting check: OLS slope of short excess move on |forecast| at entry: -0.00330309, passed: False
- Counts: cases: 81, days: 45
- Decided by: The t lies between -2 and 2 (or cannot be computed): inconclusive.
- Reading: Situation recomputed from closes (20-day std of daily returns ending at, or just before, the fall day, either accepted; bars whose fall day is in warm-up left out); a case is a holding-period short bet (forecast falling by >= 2 points below its least-negative level since the last bet, from 0 after a flat), first bet per 20-bar grid cell of each window, with a full 20-bar return inside the window; drift is the coin's mean non-overlapping 20-bar return over all its windows; t pools the cases of one day (day-clustered standard error); the size of the forecast at entry is |forecast|; the 'falling calm' regime is not refiltered since the forecast is only active there by code.
- Size: unusual move +6.00 % (t 2.02, the cases of one day together: 45 days) per case over 20 bars, 0.252 of the coin's usual move (23.80 %); normal drift in its direction -1.36 %, total +4.64 %; 81 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.000 (not below 1), 81 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d2_fresh-slide-falls-further_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d2_fresh-slide-falls-further_1d`
Measure: `measure.py`
