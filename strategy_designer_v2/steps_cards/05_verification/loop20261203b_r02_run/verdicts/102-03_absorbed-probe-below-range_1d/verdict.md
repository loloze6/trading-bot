---
plan: 102-03_absorbed-probe-below-range_1d
idea: 102-03_absorbed-probe-below-range
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (111 of 111; 90 % needed).
Evidence:
- Main measure: mean unusual 3-bar move per signal case: 0.0193362; t of the mean, cases of one day summed: 2.02995 (threshold: confirm: mean > 0 with t >= 2 (day-clustered) and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean unusual move (median forecast split): 0.013761, passed: True
- Counts: cases (signal days): 48, distinct days of the cases: 40
- Decided by: Confirm rule met: mean unusual move above 0 with t >= 2, and the upper half beats the lower half.
- Reading: situation computed from prices as low below the min low of the 20 prior bars of the same window with close at or above it, long side = forecast > 0; active bars in a window's first 20 rows (no 20 prior bars) are left out of the agreement share; a case is a bet bar (forecast rise >= 2 from its low since the last bet) kept once per 3-bar grid cell of its window, the t clusters cases by UTC date (deviations summed per day), the 30-case minimum is applied to the number of cases, and the median split puts forecasts above the median in the upper half and the rest in the lower half.
- Size: unusual move +1.93 % (t 2.06, the cases of one day together: 40 days) per case over 3 bars, 0.244 of the coin's usual move (8.36 %); normal drift in its direction +0.21 %, total +2.15 %; 48 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (31 cases, 31 days)
Plan: `steps_cards/03_test_plan/loop20261203b_r02_run/plans/102-03_absorbed-probe-below-range_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r02_run/backtests/102-03_absorbed-probe-below-range_1d`
Measure: `measure.py`
