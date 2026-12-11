---
plan: 127-03.e1_stretched-rise-volume-burst-continues_1d
idea: 127-03.e1_stretched-rise-volume-burst-continues
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (1768 of 1768; 90 % needed).
Evidence:
- Main measure: mean excess 10-bar forward return over holding on grid bars with forecast > 0: 0.085794; t of the mean, cases of one day taken together: 2.65821 (threshold: positive with t >= 2 to confirm, negative with t <= -2 to reject, at least 30 independent cases)
- Supporting check: mean excess above median forecast minus at or below median: 0.0895893, passed: True
- Counts: independent cases (days): 87, cases (coin-grid bars): 169
- Decided by: mean excess positive with t >= 2 over at least 30 independent cases, and the supporting check passes.
- Reading: situation check: the 5-bar volume ratio is recomputed from volumes within each window (mean of last 5 bars over the mean of the 30 before), the stretch is read from the recorded last_history_value (recomputed only where missing), and active bars whose values cannot be computed for lack of in-window history (452) are left out of the share; independent cases are the distinct days the cases fall on (cases of one day taken together, as the t), the t uses deviations summed per day, and holding is each coin's mean 10-bar return on the same non-overlapping grid of all its windows.
- Size: unusual move +4.63 % (t 2.50, the cases of one day together: 273 days) per case over 10 bars, 0.211 of the coin's usual move (16.61 %); normal drift in its direction +1.62 %, total +6.24 %; 344 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (44 cases, 44 days)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/127-03.e1_stretched-rise-volume-burst-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/127-03.e1_stretched-rise-volume-burst-continues_1d`
Measure: `measure.py`
