---
plan: 140-01_heavy-volume-up-bar-continuation_4h
idea: 140-01_heavy-volume-up-bar-continuation
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 6-bar return of signal bars over the coin's normal drift (before costs): 0.00138518; t of the mean, cases of one day taken together: 1.45129 (threshold: confirm: mean > 0 with day-clustered t >= 2 (and slope t >= 2); reject: t <= -2)
- Supporting check: OLS slope of excess 6-bar return on raw log volume ratio (t): 6.28719, passed: True
- Counts: distinct days with cases: 3293, cases: 12838, cases with raw volume ratio: 12838
- Decided by: Neither rule met: the main t is between -2 and 2, or the main t >= 2 with a volume slope t between -2 and 2.
- Reading: Active bars whose situation cannot be computed (no previous close or no 30-bar volume history in the window) are left out of the check; the day of a case is the UTC date of its bar's timestamp; the slope's t is the ordinary OLS t of excess return on the raw log volume ratio; the 100-day minimum count makes the status 'not observable' when not reached; the reject rule is checked before the confirm rule.
- Size: unusual move +0.14 % (t 1.45, the cases of one day together: 3293 days) per case over 6 bars, 0.020 of the coin's usual move (5.50 %); normal drift in its direction +0.19 %, total +0.33 %; 12838 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.451 (not below 1), 3293 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/140-01_heavy-volume-up-bar-continuation_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/140-01_heavy-volume-up-bar-continuation_4h`
Measure: `measure.py`
