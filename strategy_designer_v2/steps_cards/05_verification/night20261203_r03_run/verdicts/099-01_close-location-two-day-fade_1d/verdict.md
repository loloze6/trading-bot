---
plan: 099-01_close-location-two-day-fade_1d
idea: 099-01_close-location-two-day-fade
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2952 of 2952; 90 % needed).
Evidence:
- Main measure: upper-third minus lower-third mean 2-bar excess return (by close location): -0.00395198; Welch t: -1.20162 (threshold: confirm: negative with Welch t <= -2 (and supporting check passes); reject: positive with Welch t >= +2)
- Supporting check: book timing gain on rising-calm days (mean daily gain before costs minus market part): -3.7482e-05, passed: False
- Counts: upper third grid cases: 486, lower third grid cases: 486, in-regime grid cases: 1457
- Decided by: Welch t lies between -2 and +2, which the plan calls inconclusive.
- Reading: Thirds are pooled over all coins' in-regime grid cases (upper: close_loc >= its 2/3 quantile, lower: <= its 1/3 quantile, ties kept), drift is each coin's mean non-overlapping 2-bar return over all its windows, the regime-day timing uses each bar's held position times the next close-to-close return minus the position times the coin's mean daily return, and the plan's 'fewer cases -> inconclusive' is reported as 'not observable' per the workflow.
- Size: unusual move +0.02 % (t 0.08, the cases of one day together: 646 days) per case over 2 bars, 0.020 of the coin's usual move (6.69 %); normal drift in its direction -0.28 %, total -0.26 %; 1084 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.202 (not below 1), 486 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/099-01_close-location-two-day-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/099-01_close-location-two-day-fade_1d`
Measure: `measure.py`
