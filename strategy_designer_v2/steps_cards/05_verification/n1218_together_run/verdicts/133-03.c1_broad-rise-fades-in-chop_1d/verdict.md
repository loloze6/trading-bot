---
plan: 133-03.c1_broad-rise-fades-in-chop_1d
idea: 133-03.c1_broad-rise-fades-in-chop
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (2174 of 2174; 90 % needed).
Evidence:
- Main measure: mean short-direction 5-day unusual move (return minus drift): -0.00021141; t of the mean, cases clustered by day: -0.0354638 (threshold: confirm: mean > 0 with t >= 2 and check > 0; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move above-median size minus below-median size: 0.00835553, passed: True
- Counts: distinct days carrying cases: 402, cases: 845
- Decided by: The t of the mean unusual move lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.035 (below 1), 402 cases (30 needed).
- Reading: Situation computed from closes inside each window (own close vs 3 bars earlier; other coins' share up = up / coins with both closes), active bars whose 3-day values cannot be computed in-window left out of the agreement; cases are short bets (forecast rise of >= 2 points on the short side) taken first per 5-bar grid cell with a full in-window 5-bar return, drift = coin's mean 5-bar return on the window grids, t clusters cases by UTC day, check excludes cases at the median size, and the plan's 'fewer than 30 distinct days' rule is applied as the minimum count (not observable).
- Size: unusual move -0.02 % (t -0.04, the cases of one day together: 402 days) per case over 5 bars, -0.005 of the coin's usual move (12.20 %); normal drift in its direction -0.70 %, total -0.72 %; 845 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.035 (below 1), 402 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-03.c1_broad-rise-fades-in-chop_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-03.c1_broad-rise-fades-in-chop_1d`
Measure: `measure.py`
