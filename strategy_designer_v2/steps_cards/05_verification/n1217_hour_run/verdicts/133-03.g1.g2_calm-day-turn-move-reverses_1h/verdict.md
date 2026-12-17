---
plan: 133-03.g1.g2_calm-day-turn-move-reverses_1h
idea: 133-03.g1.g2_calm-day-turn-move-reverses
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (13093 of 13093; 90 % needed).
Evidence:
- Main measure: forecast-weighted excess 8-bar return after the 00:00 UTC bar: 0.000703756; t from per-day sums (cases of one day as one piece of evidence): 1.23033 (threshold: positive with t >= 2 to confirm; negative with t <= -2 to reject (t from per-day sums))
- Supporting check: top minus bottom third (by |forecast|) mean signed excess 8-bar return (Welch difference): 0.000302161, passed: True
- Counts: cases: 12992, distinct days with cases: 2507
- Decided by: The t of the forecast-weighted excess return lies between -2 and 2.
- Reading: Cases are all bars with a nonzero forecast (one per coin per day, so their 8-bar returns do not overlap), the holding mean is each coin's mean 8-bar return on the non-overlapping grid of all its windows, the day is the UTC date of the case bar's close, thirds are cut on all cases pooled sorted by |forecast|, the supporting check passes when the top-minus-bottom difference is above 0, and counts below the minimums give 'not observable'.
- Size: unusual move +0.05 % (t 1.25, the cases of one day together: 2386 days) per case over 8 bars, 0.017 of the coin's usual move (2.94 %); normal drift in its direction -0.00 %, total +0.05 %; 10826 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.230 (not below 1), 2507 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_hour_run/plans/133-03.g1.g2_calm-day-turn-move-reverses_1h.md`
Record: `steps_cards/04_backtest/n1217_hour_run/backtests/133-03.g1.g2_calm-day-turn-move-reverses_1h`
Measure: `measure.py`
