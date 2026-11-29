---
plan: 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d
idea: 058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean excess next-day return: 0.00491189; day-clustered t of the weighted mean: 1.59228 (threshold: confirm: positive with t >= 2 (and top-minus-bottom third > 0); reject: negative with t <= -2)
- Supporting check: top third minus bottom third mean excess next-day return: 0.00677285, passed: True
- Counts: cases: 3784, distinct days: 973
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation bars are bars where the recorded scaled return (recomputed from prices if missing) is below 0, on the long side; the t is a day-clustered t of the weighted mean (per-day sums of w*(x-mean), with G/(G-1) correction); thirds are split by sorted forecast with np.array_split and compared on unweighted mean excess returns; the plan's minimum of 100 cases on 60 days is applied as 'not observable'.
- Size: unusual move +0.32 % (t 1.22, the cases of one day together: 700 days) per case over 1 bars, 0.064 of the coin's usual move (4.79 %); normal drift in its direction +0.09 %, total +0.41 %; 2423 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.592 (not below 1), 3784 cases (30 needed)
Plan: `steps_cards/03_test_plan/night8_choppycalm_run/plans/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d.md`
Record: `steps_cards/04_backtest/night8_choppycalm_run/common/backtests/058-02.b1.g1.b2.b1_agitated-falling-selloffs-rebound_1d`
Measure: `measure.py`
