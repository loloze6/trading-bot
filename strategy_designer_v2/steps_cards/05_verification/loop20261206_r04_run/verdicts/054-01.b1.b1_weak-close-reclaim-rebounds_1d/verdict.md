---
plan: 054-01.b1.b1_weak-close-reclaim-rebounds_1d
idea: 054-01.b1.b1_weak-close-reclaim-rebounds
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (72 of 72; 90 % needed).
Evidence:
- Main measure: 10-day return of cases minus falling-agitated baseline days: 0.0189342; Welch t: 0.744998 (threshold: cases minus baseline above 0 with Welch t >= 2 to confirm (with the supporting check); below 0 with t <= -2 to reject)
- Supporting check: upper-half minus lower-half mean 10-day return (split at median forecast): -0.0475981, passed: False
- Counts: cases: 39, distinct days: 30, baseline days: 259
- Decided by: Welch t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.745 (below 1), 39 cases (30 needed).
- Reading: the situation is the day's low strictly below the lowest low of the 30 prior bars of the same window with the close at or above it, active bars with under 30 prior bars in the window are left out of the agreement; a case is a bet (forecast rising by at least 2 above its lowest positive level since the last bet, from 0 after a flat), counted once per non-overlapping 10-bar grid cell of its window (the first one), with its 10-bar return inside the window; the baseline is every grid bar (positions 0, 10, 20, ... of each window) of every coin of the record whose regime_trend is falling and regime_agitation agitated; the supporting split puts cases with forecast above the median in the upper half and the rest in the lower half; a minimum count not reached gives not observable.
- Size: unusual move +2.62 % (t 0.84, the cases of one day together: 30 days) per case over 10 bars, 0.153 of the coin's usual move (16.90 %); normal drift in its direction +0.65 %, total +3.28 %; 39 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.745 (below 1), 39 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/054-01.b1.b1_weak-close-reclaim-rebounds_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/054-01.b1.b1_weak-close-reclaim-rebounds_1d`
Measure: `measure.py`
