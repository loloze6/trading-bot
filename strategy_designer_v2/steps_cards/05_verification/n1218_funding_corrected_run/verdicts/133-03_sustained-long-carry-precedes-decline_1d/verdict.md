---
plan: 133-03_sustained-long-carry-precedes-decline_1d
idea: 133-03_sustained-long-carry-precedes-decline
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled slope of 5-bar excess return on forecast (non-overlapping grid): -0.000427573; slope t, cases of a day clustered: -0.656702 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: none
- Counts: non-overlapping cases with a non-zero forecast: 4627, distinct days: 451
- Decided by: Inconclusive rule: t lies between -2 and +2. No effect (common/verdicts.md): t in the idea's direction -0.657 (below 1), 4627 cases (30 needed).
- Reading: Grid at positions 0,5,10,... of each window; coin mean 5-bar return over all grid cases of all its windows; regression on grid cases with a non-zero forecast only (the plan's cases); t from a day-clustered standard error with a G/(G-1) correction; plan's 'fewer than that is inconclusive' reported as 'not observable' per the workflow.
- Size: unusual move -0.10 % (t -0.21, the cases of one day together: 881 days) per case over 5 bars, -0.013 of the coin's usual move (11.95 %); normal drift in its direction +0.27 %, total +0.17 %; 1573 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.657 (below 1), 4627 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-03_sustained-long-carry-precedes-decline_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-03_sustained-long-carry-precedes-decline_1d`
Measure: `measure.py`
