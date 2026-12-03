---
plan: 103-02.g1.d1.b1_wide-day-lift-more-coins_1d
idea: 103-02.g1.d1.b1_wide-day-lift-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1986 of 1986; 90 % needed).
Evidence:
- Main measure: OLS slope of 2-bar excess forward return on forecast (choppy-calm, non-overlapping grid): 0.000882084; slope t, day-clustered: 2.82618 (threshold: confirm: t >= 2 with supporting difference > 0; reject: t <= -2)
- Supporting check: mean excess 2-bar return, forecast > 0 minus forecast = 0: 0.0109142, passed: True
- Counts: in-regime grid cases: 2098, cases with forecast above 0: 988, distinct days of cases with forecast above 0: 453, distinct days of all in-regime grid cases: 784, cases with forecast 0: 1110
- Decided by: Confirm rule: the slope's t is 2 or more and the supporting difference is above 0.
- Reading: Each coin's mean 2-bar return is taken over the non-overlapping 2-bar grid of all its windows (all regimes); the slope's t uses day-clustered standard errors (scores summed per UTC day, with G/(G-1) correction); the 30-distinct-days minimum is read as applying to the cases with forecast above 0, as the sentence attaches it to them; per the workflow, unmet minimum counts give 'not observable'.
- Size: unusual move +0.45 % (t 1.51, the cases of one day together: 580 days) per case over 2 bars, 0.066 of the coin's usual move (6.77 %); normal drift in its direction +0.20 %, total +0.65 %; 1017 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1_wide-day-lift-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/common/backtests/103-02.g1.d1.b1_wide-day-lift-more-coins_1d`
Measure: `measure.py`
