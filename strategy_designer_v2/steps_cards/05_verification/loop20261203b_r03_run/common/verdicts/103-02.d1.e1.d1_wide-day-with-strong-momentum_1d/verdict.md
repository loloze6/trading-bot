---
plan: 103-02.d1.e1.d1_wide-day-with-strong-momentum_1d
idea: 103-02.d1.e1.d1_wide-day-with-strong-momentum
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (7198 of 7198; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-day excess return on forecast (cases with forecast > 0, 3-bar grid): 0.0015909; OLS slope t, day-clustered: 2.36338 (threshold: slope t >= 2 confirms (with check mean > 0); slope t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean 3-day excess return of down-close cases with forecast above the case median: 0.00410885, passed: True
- Counts: grid cases: 2353, down-close check cases: 564, days with cases: 726
- Decided by: The slope t is 2 or more and the down-close check's mean excess return is above 0.
- Reading: The situation is any bar whose raw range-to-20-day-return-std ratio (last_history_value, recomputed from prices where missing) is positive, held long, the regime being left to the regime columns; the slope t is the OLS slope t with a day-clustered sandwich error (per-day sums of score terms, G/(G-1) correction); the coin's mean 3-day return is the mean of its non-overlapping 3-bar grid returns over all its windows; a down-close needs the previous bar in the same window; minimum counts not reached give 'not observable' as the workflow requires.
- Size: unusual move +0.37 % (t 0.83, the cases of one day together: 832 days) per case over 3 bars, 0.045 of the coin's usual move (8.81 %); normal drift in its direction +0.39 %, total +0.76 %; 1617 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e1.d1_wide-day-with-strong-momentum_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/common/backtests/103-02.d1.e1.d1_wide-day-with-strong-momentum_1d`
Measure: `measure.py`
