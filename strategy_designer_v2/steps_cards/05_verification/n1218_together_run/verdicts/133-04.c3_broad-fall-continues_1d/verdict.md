---
plan: 133-04.c3_broad-fall-continues_1d
idea: 133-04.c3_broad-fall-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-day move in the short direction (return minus normal drift): -0.00478341; t of the mean, day-clustered: -0.777483 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, larger-|forecast| half minus smaller half: -0.00248944, passed: False
- Counts: independent case-days: 290, cases: 1948
- Decided by: t of the mean unusual move lies between -2 and 2 (or sign and t disagree): neither confirm nor reject. No effect (common/verdicts.md): t in the idea's direction -0.777 (below 1), 290 cases (30 needed).
- Reading: Active bars whose own 3-bar return cannot be computed inside the window (first 3 rows) or whose fall share is unknown are left out of the situation check; the fall share is the recorded broad_fall raw value (recomputed from other_close columns where missing); cases are grid bars (positions 0,5,10,... of each window) with forecast < 0 and a 5-bar return inside the window; drift is the coin's mean 5-bar return on the same grid over all its windows; t is the mean over a day-clustered standard error (deviations summed per calendar day); the larger-share half is |forecast| strictly above the median, the smaller-share half at or below it; the plan's 30 case-day minimum maps to 'not observable'.
- Size: unusual move +0.42 % (t 0.96, the cases of one day together: 707 days) per case over 5 bars, 0.027 of the coin's usual move (12.20 %); normal drift in its direction -0.70 %, total -0.28 %; 3331 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.777 (below 1), 290 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_together_run/plans/133-04.c3_broad-fall-continues_1d.md`
Record: `steps_cards/04_backtest/n1218_together_run/backtests/133-04.c3_broad-fall-continues_1d`
Measure: `measure.py`
