---
plan: 060-01.d1.b1_wide-day-upper-close-next-day-fade_1d
idea: 060-01.d1.b1_wide-day-upper-close-next-day-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (264 of 264; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean next-day short excess return (vs coin's mean daily return): 0.00116028; t of weighted mean, cases summed per day: 0.189277 (threshold: confirm: mean > 0 with t >= 2 and supporting difference > 0; reject: mean < 0 with t <= -2)
- Supporting check: short excess, |forecast|>=10 minus |forecast|<10 (Welch t 0.919): 0.0067141, passed: True
- Counts: distinct case days: 146, case bars: 263, cases |forecast| >= 10: 187, cases |forecast| < 10: 76
- Decided by: Neither the confirm nor the reject rule is met (t between -2 and 2 or the sign does not match). No effect (common/verdicts.md): t in the idea's direction +0.189 (below 1), 76 cases (30 needed).
- Reading: Situation computed from prices as (high-low)/close over the 20-bar std of daily returns >= 2 (accepting either previous or current close as the range's base, 1% tolerance, and the detector's recorded regime on a window's first 20 bars) and close position >= 0 (location >= 0.5); the weighted t uses a day-clustered standard error of the weighted mean; the supporting check uses unweighted group means; the plan's 30-case-day minimum is applied as 'not observable'.
- Size: unusual move -0.02 % (t -0.03, the cases of one day together: 127 days) per case over 1 bars, -0.002 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.13 %; 227 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.189 (below 1), 76 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/060-01.d1.b1_wide-day-upper-close-next-day-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/060-01.d1.b1_wide-day-upper-close-next-day-fade_1d`
Measure: `measure.py`
