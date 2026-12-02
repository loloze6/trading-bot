---
plan: 058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation_1d
idea: 058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (17372 of 17372; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean signed excess 5-bar return: 0.00335193; t, cases of one day pooled: 0.711971 (threshold: confirm: mean > 0 with t >= 2 and convexity check passes; reject: mean < 0 with t <= -2)
- Supporting check: upper minus lower half: mean signed excess per unit |raw position|: 0.00046054, passed: True
- Counts: grid cases: 3373, distinct days: 507
- Decided by: The t of the weighted mean signed excess return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.712 (below 1), 3373 cases (30 needed).
- Reading: Situation side taken as the sign of the raw 20-day range position (positive = long, negative = short), recomputed from prices where unrecorded; the coin's mean 5-bar return is over all its grid bars in all windows; the day-pooled t uses per-day summed weighted deviations with a G/(G-1) correction; the supporting check splits cases into |raw| >= median (upper) and < median (lower) and compares mean signed excess divided by mean |raw| in each half; unmet minimum counts give 'not observable'.
- Size: unusual move +0.44 % (t 1.38, the cases of one day together: 1168 days) per case over 5 bars, 0.039 of the coin's usual move (11.28 %); normal drift in its direction +0.01 %, total +0.45 %; 2906 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.712 (below 1), 3373 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2.b2_calm-range-edge-continuation_1d`
Measure: `measure.py`
