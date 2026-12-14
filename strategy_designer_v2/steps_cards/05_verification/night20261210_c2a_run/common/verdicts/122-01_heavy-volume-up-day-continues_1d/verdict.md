---
plan: 122-01_heavy-volume-up-day-continues_1d
idea: 122-01_heavy-volume-up-day-continues
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (8603 of 8603; 90 % needed).
Evidence:
- Main measure: Welch t of mean excess 5-bar return, top third minus bottom third of volume ratio (up days in rising regime): 0.0450962; Welch t: 4.11445 (threshold: confirm: positive with Welch t >= 2 and top-third mean excess > 0; reject: Welch t <= -2; at least 100 cases per third)
- Supporting check: top third mean excess 5-bar return > 0: 0.0300321, passed: True
- Counts: cases in total: 1683, cases in the bottom third: 561, cases in the middle third: 561, cases in the top third: 561
- Decided by: Top minus bottom third is positive with Welch t >= 2 and the top third's mean excess return is above 0.
- Reading: Situation check uses only the up close (1-bar close change > 0 within the window, first bar of each window left out), the rising regime being the plan's Regime line and so not part of it; side long; cases pooled over all coins and split into three equal-size thirds by sorted recorded volume ratio (stable sort, extra cases to the lower thirds), the coin's mean 5-bar return taken on the same 5-bar grid of all its windows, and a third below 100 cases read as 'not observable'.
- Size: unusual move +0.07 % (t 0.16, the cases of one day together: 1242 days) per case over 5 bars, 0.002 of the coin's usual move (12.03 %); normal drift in its direction +0.82 %, total +0.89 %; 3180 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/122-01_heavy-volume-up-day-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/common/backtests/122-01_heavy-volume-up-day-continues_1d`
Measure: `measure.py`
