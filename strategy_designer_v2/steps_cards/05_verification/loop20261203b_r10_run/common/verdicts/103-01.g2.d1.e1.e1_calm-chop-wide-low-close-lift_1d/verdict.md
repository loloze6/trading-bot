---
plan: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d
idea: 103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (5556 of 5556; 90 % needed).
Evidence:
- Main measure: t of the OLS slope of 2-bar excess return on the forecast, pooled, on the 2-bar grid in choppy calm: 4.58862; OLS slope t: 4.58862 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; on at least 100 grid cases)
- Supporting check: none
- Counts: grid cases in the regime: 2780
- Decided by: The slope is positive with t = 4.59 >= 2 on 2780 grid cases (confirm rule).
- Reading: Regime bars are regime_trend 'choppy' and regime_agitation 'calm'; 'forecast recorded' means a non-missing forecast (zeros included); grid cells are positions 0, 2, 4, ... of each window with a full 2-bar return inside it; the coin's mean is that of its grid 2-bar returns over all its windows; t is the ordinary OLS slope t.
- Size: unusual move +0.01 % (t 0.05, the cases of one day together: 978 days) per case over 2 bars, -0.003 of the coin's usual move (7.29 %); normal drift in its direction +0.20 %, total +0.22 %; 2088 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/common/backtests/103-01.g2.d1.e1.e1_calm-chop-wide-low-close-lift_1d`
Measure: `measure.py`
