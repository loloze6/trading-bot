---
plan: 058-01_calm-range-top-drifts-down_1d
idea: 058-01_calm-range-top-drifts-down
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1288 of 1288; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (5-bar return - coin's mean 5-bar return) on short grid cases: -0.00162787; ordinary t of the mean: -0.219171 (threshold: confirm: mean > 0 with t >= 2 (and supporting difference < 0); reject: mean < 0 with t <= -2)
- Supporting check: mean excess 5-bar return, strongest third minus weakest third by forecast size (Welch) (Welch t 0.955): 0.0143874, passed: False
- Counts: grid cases: 255, strongest third cases: 85, weakest third cases: 85
- Decided by: Inconclusive rule: the main measure's t lies between -2 and 2 (or could not be computed). No effect (common/verdicts.md): t in the idea's direction -0.219 (below 1), 85 cases (30 needed).
- Reading: Per case the value is (forecast/10) x (5-bar return minus the coin's mean 5-bar return over the non-overlapping grids of all its windows); cases are grid bars with forecast < 0 (the record's forecast is already flat outside choppy calm); thirds are cut by |forecast| after a stable ascending sort with numpy array_split; the supporting check passes when the strongest-minus-weakest difference of mean excess returns is below 0, its Welch t reported; fewer than 30 grid cases is read as not observable.
- Size: unusual move +0.24 % (t 0.32, the cases of one day together: 225 days) per case over 5 bars, 0.039 of the coin's usual move (11.05 %); normal drift in its direction -0.39 %, total -0.16 %; 297 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.219 (below 1), 85 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/058-01_calm-range-top-drifts-down_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/058-01_calm-range-top-drifts-down_1d`
Measure: `measure.py`
