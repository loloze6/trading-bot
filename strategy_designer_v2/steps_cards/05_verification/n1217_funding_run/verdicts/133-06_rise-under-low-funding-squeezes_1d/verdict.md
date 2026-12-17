---
plan: 133-06_rise-under-low-funding-squeezes_1d
idea: 133-06_rise-under-low-funding-squeezes
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-bar move of long cases (return from signal close minus coin's normal 3-bar drift), before costs: -0.00464118; t of the mean, cases of one day taken together: -1.65213 (threshold: confirm: mean > 0 with day-clustered t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move, upper minus lower half by forecast size: 0.00239696, passed: True
- Counts: cases: 2979, distinct days: 1062
- Decided by: Inconclusive rule: the t of the mean unusual move lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.652 (below 1), 2979 cases (30 needed).
- Reading: Bets are rises of the positive forecast of at least 2 points from its lowest level since the last bet (from 0 after a flat), the first bet in each 3-bar cell of each window's grid (positions 0,3,6,...) is the case and needs a close 3 bars later in the same window; the normal drift is the coin's mean 3-bar return on that grid over all windows; t uses deviations summed per signal day (UTC date) with a G/(G-1) correction; the median split puts forecasts above the median in the upper half and the rest in the lower half; the minimum counts (100 cases, 50 days) give 'not observable'; in the situation check the 1-day return of a window's first bar uses its open, and the gap is the recorded raw value, recomputed from funding_rate only where missing.
- Size: unusual move -0.46 % (t -1.65, the cases of one day together: 1062 days) per case over 3 bars, -0.051 of the coin's usual move (9.25 %); normal drift in its direction +0.33 %, total -0.14 %; 2979 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.652 (below 1), 2979 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/133-06_rise-under-low-funding-squeezes_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-06_rise-under-low-funding-squeezes_1d`
Measure: `measure.py`
