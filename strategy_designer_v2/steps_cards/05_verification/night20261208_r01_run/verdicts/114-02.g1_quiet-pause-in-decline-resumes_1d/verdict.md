---
plan: 114-02.g1_quiet-pause-in-decline-resumes_1d
idea: 114-02.g1_quiet-pause-in-decline-resumes
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (13241 of 13241; 90 % needed).
Evidence:
- Main measure: OLS slope of y (short's 10-bar excess gain over holding) on abs(forecast): -0.00237633; OLS slope t: -2.07118 (threshold: confirm: slope t >= +2 and mean y > 0; reject: slope t <= -2; otherwise inconclusive; at least 30 independent cases)
- Supporting check: mean of y above 0: 0.00719564, passed: True
- Counts: independent cases: 1270
- Decided by: The slope's t is -2 or less: quieter weeks are followed by smaller falls than holding. No effect (common/verdicts.md): the plan's reject rule is met.
- Reading: Situation bars are falling-regime bars with a finite quietness value (graded, so any value counts) and the expected side is short; the grid is positions 0,10,20,... of each window with a forward close inside the window, holding is the coin's mean 10-bar return on that grid over all its windows, the slope's t is the ordinary OLS t, and fewer than 30 cases gives 'not observable'.
- Size: unusual move +0.65 % (t 0.95, the cases of one day together: 607 days) per case over 10 bars, 0.029 of the coin's usual move (16.53 %); normal drift in its direction -1.29 %, total -0.64 %; 1276 cases
- Effect check (common/verdicts.md): no effect: the plan's reject rule is met
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-02.g1_quiet-pause-in-decline-resumes_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-02.g1_quiet-pause-in-decline-resumes_1d`
Measure: `measure.py`
