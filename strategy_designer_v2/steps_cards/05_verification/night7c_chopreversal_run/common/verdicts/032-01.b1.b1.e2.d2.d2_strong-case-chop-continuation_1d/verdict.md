---
plan: 032-01.b1.b1.e2.d2.d2_strong-case-chop-continuation_1d
idea: 032-01.b1.b1.e2.d2.d2_strong-case-chop-continuation
fit: adapted
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 7-day move over cases, in the forecast's direction: 0.0124152; t of the mean, cases clustered by day: 3.00416 (threshold: confirm: mean > 0 with t >= 2 and top-minus-bottom third > 0; reject: mean < 0 with t <= -2)
- Supporting check: top-third minus bottom-third mean unusual move by abs(forecast): -0.0038568, passed: False
- Counts: cases: 3917, distinct days: 1579
- Decided by: t >= 2 but the top-minus-bottom-third difference is not above 0.
- Reading: A case is the first bet (a rise of |forecast| on its side of at least 2 points from its lowest level since the last bet, from 0 after a flat or side change) in each 7-bar cell counted from each window's first row, with the 7-bar return inside the window; the normal drift is the coin's mean 7-bar return on that grid over all windows; t is clustered by UTC day with a G/(G-1) correction; thirds are by sorted abs(forecast) split as evenly as possible; the plan's 'fewer than 30 cases or days' rule is reported as not observable; in the situation check, bars with under 30 bars of window history use the recorded regime for the situation and the 7-day move (or the raw scaled_week sign) for the side.
- Size: unusual move +1.24 % (t 3.01, the cases of one day together: 1579 days) per case over 7 bars, 0.072 of the coin's usual move (14.68 %); normal drift in its direction -0.00 %, total +1.24 %; 3917 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +3.004 (not below 1), 3917 cases (30 needed)
Plan: `steps_cards/03_test_plan/night7c_chopreversal_run/plans/032-01.b1.b1.e2.d2.d2_strong-case-chop-continuation_1d.md`
Record: `steps_cards/04_backtest/night7c_chopreversal_run/common/backtests/032-01.b1.b1.e2.d2.d2_strong-case-chop-continuation_1d`
Measure: `measure.py`
