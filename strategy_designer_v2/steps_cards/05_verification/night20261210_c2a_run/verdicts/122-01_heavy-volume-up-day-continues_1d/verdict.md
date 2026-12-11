---
plan: 122-01_heavy-volume-up-day-continues_1d
idea: 122-01_heavy-volume-up-day-continues
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (5253 of 5253; 90 % needed).
Evidence:
- Main measure: Welch t of mean excess 5-bar return, top third minus bottom third of volume ratio (up days in rising regime): 0.0449345; Welch t: 2.85985 (threshold: confirm: positive with Welch t >= 2 and top-third mean excess > 0; reject: Welch t <= -2; at least 100 cases per third)
- Supporting check: top third mean excess 5-bar return > 0: 0.0331929, passed: True
- Counts: cases in total: 1026, cases in the bottom third: 342, cases in the middle third: 342, cases in the top third: 342
- Decided by: Top minus bottom third is positive with Welch t >= 2 and the top third's mean excess return is above 0.
- Reading: Situation check uses only the up close (1-bar close change > 0 within the window, first bar of each window left out), the rising regime being the plan's Regime line and so not part of it; side long; cases pooled over all coins and split into three equal-size thirds by sorted recorded volume ratio (stable sort, extra cases to the lower thirds), the coin's mean 5-bar return taken on the same 5-bar grid of all its windows, and a third below 100 cases read as 'not observable'.
- Size: unusual move +0.19 % (t 0.35, the cases of one day together: 984 days) per case over 5 bars, 0.006 of the coin's usual move (11.99 %); normal drift in its direction +0.86 %, total +1.05 %; 1927 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.03539 on the check half (2022 onward) against +0.04493 on every window
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/122-01_heavy-volume-up-day-continues_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/122-01_heavy-volume-up-day-continues_1d`
Measure: `measure.py`
