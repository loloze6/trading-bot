---
plan: 110-01_fast-recovery-speed-rise_1d
idea: 110-01_fast-recovery-speed-rise
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (92 of 92; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move per case (long side): 0.0182191; t of the mean, cases of one day summed: 0.784462 (threshold: confirm: mean > 0 with day-clustered t >= 2 over >= 30 cases on distinct days and positive slope; reject: mean < 0 with t <= -2 over >= 30 cases on distinct days)
- Supporting check: slope of unusual move on signal-bar forecast: None, passed: None
- Counts: cases: 28, cases on distinct days: 27, active_bars: 92
- Decided by: Only 27 distinct days carry cases, below the plan's minimum of 30 cases on distinct days.
- Reading: Situation bars are those where the raw recovery_speed value (last_history_value) is positive, i.e. a regained sharp fall, on the long side (forecast > 0), regime left out of this check; a case is the first bet (forecast rise of >= 2 points from its lowest positive level since the last bet, from 0 after flat) in each 5-bar grid cell from each window's first row; the 30-case minimum is counted as distinct case days; the day-clustered t uses per-day summed deviations with a G/(G-1) correction.
- Size: unusual move +1.82 % (t 0.80, the cases of one day together: 27 days) per case over 5 bars, 0.168 of the coin's usual move (11.90 %); normal drift in its direction +0.84 %, total +2.66 %; 28 cases
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/110-01_fast-recovery-speed-rise_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/110-01_fast-recovery-speed-rise_1d`
Measure: `measure.py`
