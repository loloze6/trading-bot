---
plan: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d
idea: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2310 of 2310; 90 % needed).
Evidence:
- Main measure: t of the OLS slope of 2-bar excess return on the forecast, pooled, on the 2-bar grid in choppy calm: 3.64535; OLS slope t: 3.64535 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; on at least 100 grid cases)
- Supporting check: none
- Counts: grid cases in the regime: 1159
- Decided by: The slope is positive with t = 3.65 >= 2 on 1159 grid cases (confirm rule).
- Reading: Regime bars are regime_trend 'choppy' and regime_agitation 'calm'; 'forecast recorded' means a non-missing forecast (zeros included); grid cells are positions 0, 2, 4, ... of each window with a full 2-bar return inside it; the coin's mean is that of its grid 2-bar returns over all its windows; t is the ordinary OLS slope t.
- Size: unusual move +0.21 % (t 0.70, the cases of one day together: 576 days) per case over 2 bars, 0.027 of the coin's usual move (7.02 %); normal drift in its direction +0.18 %, total +0.38 %; 852 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +2.543 on the check half (2022 onward) against +3.645 on every window
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d`
Measure: `measure.py`
