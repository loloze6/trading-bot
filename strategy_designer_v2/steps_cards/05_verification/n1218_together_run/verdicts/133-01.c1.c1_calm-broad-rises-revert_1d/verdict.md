---
plan: 133-01.c1.c1_calm-broad-rises-revert_1d
idea: 133-01.c1.c1_calm-broad-rises-revert
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (4099 of 4099; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move after short bets (short direction): -0.0026636; t of the mean, same-day cases summed: -0.506445 (threshold: mean > 0 with day-clustered t >= 2 (confirm), t <= -2 (reject), with at least 30 distinct case days)
- Supporting check: top-half |forecast| mean unusual move minus bottom-half: -0.00398275, passed: False
- Counts: distinct case days: 408, cases: 1453
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.506 (below 1), 408 cases (30 needed).
- Reading: Situation recomputed from prices inside each window (coin 3-bar close return > 0 and, among the other coins with a valid 3-bar return on that bar, a share strictly rising > 0.5), bars whose situation cannot be computed (first 3 bars of a window) left out of the check; a case is a short-side bet (|forecast| rising >= 2 points from its lowest level on the short side since the last bet, reset at flat or a side change), the first such bet in each 5-bar grid cell (positions 0,5,10,... of each window), its return taken from the signal bar's close over 5 bars inside the window; normal drift is the coin's mean 5-bar return on the same grid over all its windows; the t clusters cases by UTC calendar day of the signal bar (deviations summed per day, G/(G-1) correction); the supporting check compares cases with |forecast| strictly above vs strictly below the median of the cases' |forecast| (not computable, so not passed, if either side is empty); the plan's 30-day minimum is applied as 'not observable'.
- Size: unusual move -0.27 % (t -0.51, the cases of one day together: 408 days) per case over 5 bars, -0.016 of the coin's usual move (11.90 %); normal drift in its direction -0.50 %, total -0.77 %; 1453 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.506 (below 1), 408 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-01.c1.c1_calm-broad-rises-revert_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-01.c1.c1_calm-broad-rises-revert_1d`
Measure: `measure.py`
