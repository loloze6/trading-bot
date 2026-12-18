---
plan: 133-05.g3.d1_outsized-rise-then-rise_1d
idea: 133-05.g3.d1_outsized-rise-then-rise
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move over the cases: -0.00110585; t of the mean, cases of one day taken together: -0.356714 (threshold: t >= 2 (with the supporting check) confirms; t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean unusual move, upper minus lower half of forecast: 0.0071384, passed: True
- Counts: independent days with cases: 1636, cases: 5276
- Decided by: The t of the mean unusual move is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.357 (below 1), 1636 cases (30 needed).
- Reading: A case is a long bet (a forecast rise of at least 2 points from its lowest level since the last bet, from 0 after a flat), taken once per 5-bar grid cell of each window (its first bet), with the 5-bar return inside the window minus the coin's mean non-overlapping 5-bar return over all its windows; the t clusters cases by UTC day; the median split puts cases at or above the median forecast in the upper half; fewer than 100 days with cases is reported as not observable, as the workflow's minimum-count rule asks.
- Size: unusual move -0.11 % (t -0.36, the cases of one day together: 1636 days) per case over 5 bars, -0.009 of the coin's usual move (12.14 %); normal drift in its direction +0.80 %, total +0.69 %; 5276 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.357 (below 1), 1636 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d1_outsized-rise-then-rise_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d1_outsized-rise-then-rise_1d`
Measure: `measure.py`
