---
plan: 058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation_1d
idea: 058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (14603 of 14603; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean signed excess 5-bar return: 0.00583178; t, cases of one day pooled: 1.30164 (threshold: confirm: mean > 0 with t >= 2 and convexity check passes; reject: mean < 0 with t <= -2)
- Supporting check: upper minus lower half: mean signed excess per unit |raw position|: 0.000374298, passed: True
- Counts: grid cases: 2852, distinct days: 465
- Decided by: The t of the weighted mean signed excess return lies between -2 and 2.
- Reading: Situation side taken as the sign of the raw 20-day range position (positive = long, negative = short), recomputed from prices where unrecorded; the coin's mean 5-bar return is over all its grid bars in all windows; the day-pooled t uses per-day summed weighted deviations with a G/(G-1) correction; the supporting check splits cases into |raw| >= median (upper) and < median (lower) and compares mean signed excess divided by mean |raw| in each half; unmet minimum counts give 'not observable'.
- Size: unusual move +0.59 % (t 1.83, the cases of one day together: 1067 days) per case over 5 bars, 0.050 of the coin's usual move (11.38 %); normal drift in its direction -0.00 %, total +0.59 %; 2458 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.302 (not below 1), 2852 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation_1d`
Measure: `measure.py`
