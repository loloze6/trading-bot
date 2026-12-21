---
plan: 134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide_1d
idea: 134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: decline per unit of sharpness, sharper half minus milder half: -0.0155706; Welch t: -0.875758 (threshold: confirm at t >= 2 (with supporting check), reject at t <= -2)
- Supporting check: mean drift-removed 20-bar decline over all cases, t with same-day cases summed: 0.0599888, passed: False
- Counts: cases: 81, cases at or above median sharpness: 41, cases below median sharpness: 40, days of cases: 45
- Decided by: The result lies between the confirm and reject rules. No effect (common/verdicts.md): t in the idea's direction -0.876 (below 1), 40 cases (30 needed).
- Reading: A case is the first short bet (forecast rise of at least 2 points on the short side) in each coin-window 20-bar grid cell, with its 20-bar return from the bet bar's close inside the window; sharpness uses the recorded raw `sharp` (recomputed from prices where missing); the halves split at the median sharpness (at or above = sharper); the supporting t clusters cases by calendar day; active bars whose situation cannot be computed inside the window are left out of the check.
- Size: unusual move +6.00 % (t 2.02, the cases of one day together: 45 days) per case over 20 bars, 0.252 of the coin's usual move (23.80 %); normal drift in its direction -1.36 %, total +4.64 %; 81 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.876 (below 1), 40 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d1.b1.d2_sharpest-falls-carry-the-slide_1d`
Measure: `measure.py`
