---
plan: 134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide_1d
idea: 134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: mean short-side unusual 20-bar move of signal cases (vs coin's normal 20-bar drift): 0.0599888; t of the mean, cases of one day grouped: 1.99998 (threshold: confirm: mean > 0 with day-clustered t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: sharper-minus-milder short-side unusual move (median split of |fall_size|): -0.0181342, passed: False
- Counts: cases: 81, distinct days: 45
- Decided by: The t lies between -2 and 2, meeting neither the confirm nor the reject rule.
- Reading: Situation computed from the recorded fall_size raw value (recomputed from closes when missing) and the 2-bar close return, bars where it cannot be computed left out of the agreement; a case is the first short bet (forecast rise of >= 2 points on the short side) in falling calm per coin per 20-bar grid cell of its window, cases without a 20-bar forward close in the window dropped; the day-clustered t sums deviations per UTC day with a D/(D-1) correction; the sharper half is |fall_size| strictly above the median, the rest milder.
- Size: unusual move +6.00 % (t 2.02, the cases of one day together: 45 days) per case over 20 bars, 0.252 of the coin's usual move (23.80 %); normal drift in its direction -1.36 %, total +4.64 %; 81 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.000 (not below 1), 81 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d1_sharper-fall-larger-slide_1d`
Measure: `measure.py`
