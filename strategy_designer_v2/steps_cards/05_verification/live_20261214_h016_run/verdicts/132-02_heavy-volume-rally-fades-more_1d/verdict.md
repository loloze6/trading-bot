---
plan: 132-02_heavy-volume-rally-fades-more_1d
idea: 132-02_heavy-volume-rally-fades-more
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: mean unusual 3-day short-side move after short bets (return minus coin drift, short direction), before costs: 0.0115596; t of the mean, cases of one day summed: 1.04032 (threshold: confirm: t >= 2 over >= 30 cases with heavy-minus-light > 0; reject: t <= -2 over >= 30 cases)
- Supporting check: heavy-half minus light-half mean unusual short-side move (split at median volume ratio): -0.00458785, passed: False
- Counts: cases: 54, days with cases: 48
- Decided by: The main t lies between -2 and 2 (or could not be computed) over at least 30 cases.
- Reading: The rally's 20-day standard deviation window is not stated, so a bar counts as a large rise if its return is at least 2 standard deviations of the 20 returns ending either that day or the day before, active bars without 20 in-window returns are left out of the check; a case is the first short bet (forecast rise of 2 points on the short side) in each 3-bar grid cell of a window, measured from that bar's close to 3 bars later within the window, and the median split puts cases above the median in the heavy half and the rest in the light half.
- Size: unusual move +1.16 % (t 1.05, the cases of one day together: 48 days) per case over 3 bars, 0.128 of the coin's usual move (8.81 %); normal drift in its direction -0.51 %, total +0.65 %; 54 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.040 (not below 1), 48 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/132-02_heavy-volume-rally-fades-more_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-02_heavy-volume-rally-fades-more_1d`
Measure: `measure.py`
