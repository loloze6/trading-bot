---
plan: 103-02.d1.e1.d1_wide-day-with-strong-momentum_1d
idea: 103-02.d1.e1.d1_wide-day-with-strong-momentum
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (2844 of 2844; 90 % needed).
Evidence:
- Main measure: OLS slope of 3-day excess return on forecast (cases with forecast > 0, 3-bar grid): 0.00219287; OLS slope t, day-clustered: 2.59318 (threshold: slope t >= 2 confirms (with check mean > 0); slope t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean 3-day excess return of down-close cases with forecast above the case median: 0.00312607, passed: True
- Counts: grid cases: 929, down-close check cases: 225, days with cases: 358
- Decided by: The slope t is 2 or more and the down-close check's mean excess return is above 0.
- Reading: The situation is any bar whose raw range-to-20-day-return-std ratio (last_history_value, recomputed from prices where missing) is positive, held long, the regime being left to the regime columns; the slope t is the OLS slope t with a day-clustered sandwich error (per-day sums of score terms, G/(G-1) correction); the coin's mean 3-day return is the mean of its non-overlapping 3-bar grid returns over all its windows; a down-close needs the previous bar in the same window; minimum counts not reached give 'not observable' as the workflow requires.
- Size: unusual move +0.16 % (t 0.30, the cases of one day together: 404 days) per case over 3 bars, 0.027 of the coin's usual move (8.25 %); normal drift in its direction +0.33 %, total +0.49 %; 629 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.002112 on the check half (2022 onward) against +0.002193 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-02.d1.e1.d1_wide-day-with-strong-momentum_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-02.d1.e1.d1_wide-day-with-strong-momentum_1d`
Measure: `measure.py`
