---
plan: 103-03_wide-down-day-rebound_1d
idea: 103-03_wide-down-day-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (517 of 517; 90 % needed).
Evidence:
- Main measure: mean excess 5-bar return of cases over the coin's normal drift: -0.00268524; t of the mean, cases grouped by day: -0.277597 (threshold: confirm: mean > 0 with day-grouped t >= 2 and supporting check passing; reject: mean < 0 with t <= -2; at least 30 case-days)
- Supporting check: mean excess of cases above median forecast minus below median: -0.00151549, passed: False
- Counts: case-days: 173, cases: 278
- Decided by: The t lies between -2 and 2 (or the sign and t disagree): the plan's inconclusive rule. No effect (common/verdicts.md): t in the idea's direction -0.278 (below 1), 173 cases (30 needed).
- Reading: Situation is read as the Fidelity's down day (close below open, recomputed from prices because the detector component is not recorded) on the long side, without the width grade or the regime; a case is a bet as in forecast.md 7 (a positive forecast rise of at least 2 points from its lowest positive level since the last bet, from 0 after a flat bar), the first such bet in each 5-bar grid cell counted from each window's first row, with a full 5-bar return inside the window; the normal drift is the coin's mean non-overlapping 5-bar return over all its windows; the day-clustered t uses per-day summed deviations with a D/(D-1) correction; the supporting check compares cases strictly above against strictly below the cases' median forecast; and the plan's 'fewer than 30 case-days' minimum is applied as 'not observable', per the workflow's rule on minimum counts.
- Size: unusual move -0.27 % (t -0.28, the cases of one day together: 173 days) per case over 5 bars, -0.043 of the coin's usual move (11.22 %); normal drift in its direction +0.54 %, total +0.27 %; 278 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.278 (below 1), 173 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r03_run/plans/103-03_wide-down-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r03_run/backtests/103-03_wide-down-day-rebound_1d`
Measure: `measure.py`
