---
plan: 133-01.c1_feeble-rebound-catches-up_1d
idea: 133-01.c1_feeble-rebound-catches-up
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: slope of 10-bar excess return on forecast: -0.00505357; OLS slope t: -1.50472 (threshold: slope t >= 2 with supporting check to confirm; t <= -2 to reject; at least 30 independent cases)
- Supporting check: mean 10-bar excess return of cases with forecast > 0 above 0: -0.00340401, passed: False
- Counts: independent cases: 44, cases with forecast > 0: 32
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.505 (below 1), 32 cases (30 needed).
- Reading: situation check uses only active bars where the 20-day vol and the 4-close range can be computed inside the window, and counts a fall if any common vol convention (fall day in or out of the 20 returns, ddof 0 or 1) gives z <= -2; expected side is long when the close sits below half of the t-3..t close range, short above; a case is dropped when it falls fewer than 10 days after the coin's previous counted case (overlapping 10-bar returns), cases without a close 10 bars later in their window are left out, the slope is OLS of excess return on forecast with its standard-error t, and a supporting check with no positive-forecast case fails.
- Size: unusual move -2.83 % (t -1.00, the cases of one day together: 30 days) per case over 10 bars, -0.171 of the coin's usual move (16.61 %); normal drift in its direction +0.54 %, total -2.28 %; 44 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.505 (below 1), 32 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/133-01.c1_feeble-rebound-catches-up_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/133-01.c1_feeble-rebound-catches-up_1d`
Measure: `measure.py`
