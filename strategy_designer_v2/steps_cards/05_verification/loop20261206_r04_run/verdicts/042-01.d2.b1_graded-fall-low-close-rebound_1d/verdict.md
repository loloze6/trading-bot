---
plan: 042-01.d2.b1_graded-fall-low-close-rebound_1d
idea: 042-01.d2.b1_graded-fall-low-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1124 of 1124; 90 % needed).
Evidence:
- Main measure: slope of next-bar return minus coin's normal drift on forecast (case bars): 0.00031983; slope t, cases summed per day (day-clustered): 1.02538 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: distinct case days: 475, case bars: 1110
- Decided by: |t| = 1.03 is below 2 (inconclusive rule).
- Reading: Situation check uses close location (close-low)/(high-low) < 0.5 and close below the previous close inside the same window, leaving out active bars where either cannot be computed (a window's first bar, a zero range); case bars are all bars with forecast > 0 as the criterion says, and 'cases on the same day summed together' is read as an OLS slope (with intercept) whose t uses a standard error with the cases' residual-score terms summed per UTC day (day-clustered), with the plan's 30 distinct case days treated as the minimum count.
- Size: unusual move +0.33 % (t 1.09, the cases of one day together: 379 days) per case over 1 bars, 0.063 of the coin's usual move (5.20 %); normal drift in its direction +0.10 %, total +0.43 %; 801 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.025 (not below 1), 475 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/042-01.d2.b1_graded-fall-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/042-01.d2.b1_graded-fall-low-close-rebound_1d`
Measure: `measure.py`
