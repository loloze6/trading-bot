---
plan: 087-01_near-month-high-close-falls_1d
idea: 087-01_near-month-high-close-falls
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2578 of 2578; 90 % needed).
Evidence:
- Main measure: Top-third minus bottom-third mean excess 3-bar return, thirds of |forecast|: -0.0174056; Welch t: -2.45348 (threshold: confirm: difference < 0 with Welch t <= -2 (and top-third mean excess < 0); reject: difference > 0 with Welch t >= +2)
- Supporting check: top-third mean excess 3-bar return < 0: -0.00326064, passed: True
- Counts: cases in the top third: 279, cases in the bottom third: 279, cases (non-zero forecast, 3-bar grid): 837
- Decided by: The difference (top minus bottom) is negative with Welch t <= -2 and the top third's mean excess return is below 0.
- Reading: Thirds are formed by sorting the pooled grid cases by |forecast| (stable order) and splitting into three near-equal groups; each coin's mean 3-bar return is the mean over all non-overlapping 3-bar grid returns of all its windows; the minimum of 30 cases per third is applied as 'not observable'.
- Size: unusual move +0.21 % (t 0.38, the cases of one day together: 256 days) per case over 3 bars, 0.018 of the coin's usual move (8.96 %); normal drift in its direction -0.36 %, total -0.15 %; 422 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure -0.01667 on the check half (2022 onward) against -0.01741 on every window
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/087-01_near-month-high-close-falls_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/087-01_near-month-high-close-falls_1d`
Measure: `measure.py`
