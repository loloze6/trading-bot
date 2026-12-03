---
plan: 096-03_range-top-rejection-decline_1d
idea: 096-03_range-top-rejection-decline
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (157 of 157; 90 % needed).
Evidence:
- Main measure: mean short-direction unusual 3-bar move per case: -0.0152689; t of the mean, cases clustered by day: -1.57184 (threshold: confirm: t >= 2 with positive mean; reject: t <= -2)
- Supporting check: upper minus lower |forecast| half, Welch t: None, passed: None
- Counts: independent case-days: 96, cases: 130
- Decided by: The main t is between -2 and 2 (or its mean is not positive), meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction -1.572 (below 1), 96 cases (30 needed).
- Reading: The situation is rebuilt per window from prices (high at or above the max high of the prior 30 bars, close below it), active bars without 30 prior bars in their window are left out of the agreement; a case is a short bet (forecast deepening on the short side by at least 2 points from its shallowest level since the last bet, from 0 after flat), the first such bet in each cell of a 3-bar grid counted from each window's first row, with its 3-bar return from that bar's close inside the window; the drift is the coin's mean 3-bar return on the same grid over all its windows; the t clusters cases by UTC day; the median split puts cases with |forecast| above the median in the upper half and the rest in the lower half; fewer than 30 case-days is reported as not observable.
- Size: unusual move -1.53 % (t -1.58, the cases of one day together: 96 days) per case over 3 bars, -0.191 of the coin's usual move (8.16 %); normal drift in its direction -0.22 %, total -1.75 %; 130 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.572 (below 1), 96 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/096-03_range-top-rejection-decline_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/096-03_range-top-rejection-decline_1d`
Measure: `measure.py`
