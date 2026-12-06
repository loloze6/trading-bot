---
plan: 103-02.g1.d1.b1_wide-day-lift-more-coins_1d
idea: 103-02.g1.d1.b1_wide-day-lift-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1305 of 1305; 90 % needed).
Evidence:
- Main measure: OLS slope of 2-bar excess forward return on forecast (choppy-calm, non-overlapping grid): 0.000836712; slope t, day-clustered: 2.3258 (threshold: confirm: t >= 2 with supporting difference > 0; reject: t <= -2)
- Supporting check: mean excess 2-bar return, forecast > 0 minus forecast = 0: 0.00887312, passed: True
- Counts: in-regime grid cases: 1380, cases with forecast above 0: 651, distinct days of cases with forecast above 0: 360, distinct days of all in-regime grid cases: 652, cases with forecast 0: 729
- Decided by: Confirm rule: the slope's t is 2 or more and the supporting difference is above 0.
- Reading: Each coin's mean 2-bar return is taken over the non-overlapping 2-bar grid of all its windows (all regimes); the slope's t uses day-clustered standard errors (scores summed per UTC day, with G/(G-1) correction); the 30-distinct-days minimum is read as applying to the cases with forecast above 0, as the sentence attaches it to them; per the workflow, unmet minimum counts give 'not observable'.
- Size: unusual move +0.21 % (t 0.62, the cases of one day together: 450 days) per case over 2 bars, 0.024 of the coin's usual move (6.76 %); normal drift in its direction +0.19 %, total +0.40 %; 671 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0006622 on the check half (2022 onward) against +0.0008367 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/103-02.g1.d1.b1_wide-day-lift-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/103-02.g1.d1.b1_wide-day-lift-more-coins_1d`
Measure: `measure.py`
