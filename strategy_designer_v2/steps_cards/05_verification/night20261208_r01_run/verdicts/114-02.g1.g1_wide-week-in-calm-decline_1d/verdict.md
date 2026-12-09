---
plan: 114-02.g1.g1_wide-week-in-calm-decline_1d
idea: 114-02.g1.g1_wide-week-in-calm-decline
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (7161 of 7161; 90 % needed).
Evidence:
- Main measure: top-third minus bottom-third |forecast| drift-adjusted 10-bar return, falling calm grid bars: -0.0474476; Welch t: -3.15651 (threshold: Welch t <= -2 confirms (with supporting check), t >= +2 rejects, otherwise inconclusive; at least 30 grid cases per tercile)
- Supporting check: mean drift-adjusted 10-bar return over all grid cases < 0: -0.00229926, passed: True
- Counts: grid cases: 694, top tercile cases: 231, bottom tercile cases: 231
- Decided by: Top-minus-bottom Welch t <= -2 and the mean drift-adjusted return over all grid cases is below 0: the confirm rule.
- Reading: Situation check: active bars must have a positive raw week width (recomputed as a non-zero range of the 5 prior closes where not recorded) and a negative forecast; terciles are cut by rank of |forecast| over all pooled falling-calm grid cases (n//3 lowest and n//3 highest, ties broken by coin, window and time), grid cases with forecast 0 included; the coin's drift is its mean 10-bar return on the non-overlapping grid of all its windows and bars; a tercile below 30 cases is 'not observable'.
- Size: unusual move +0.29 % (t 0.33, the cases of one day together: 412 days) per case over 10 bars, 0.020 of the coin's usual move (16.47 %); normal drift in its direction -0.96 %, total -0.67 %; 725 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure -0.04748 on the check half (2022 onward) against -0.04745 on every window
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-02.g1.g1_wide-week-in-calm-decline_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-02.g1.g1_wide-week-in-calm-decline_1d`
Measure: `measure.py`
