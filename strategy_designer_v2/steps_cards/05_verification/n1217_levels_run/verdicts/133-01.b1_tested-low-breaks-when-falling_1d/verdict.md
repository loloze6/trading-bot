---
plan: 133-01.b1_tested-low-breaks-when-falling_1d
idea: 133-01.b1_tested-low-breaks-when-falling
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (718 of 718; 90 % needed).
Evidence:
- Main measure: mean short-side unusual 5-bar move (return minus coin drift, short direction): 0.00572698; t of the mean, cases summed per day: 1.052 (threshold: confirm: mean > 0 with day-clustered t >= 2 and supporting check passing; reject: mean < 0 with t <= -2)
- Supporting check: upper minus lower half (median |forecast|) mean unusual move, Welch t >= 1: None, passed: False
- Counts: distinct case days: 272, cases: 333
- Decided by: The t of the mean short-side unusual move lies between -2 and 2.
- Reading: The tests cluster count is not recorded, so it is recomputed from lows (swing low = low under the 2 bars before and not above the 2 after, confirmed 2 bars later, within the last 90 bars; >=3 within 1.5 % of the nearest low under the close or of the close), trusting the detector's regime where the window lacks 90 bars of history; cases are short bets of >=2 forecast points, first per 5-bar grid cell; the plan's 30-distinct-case-days minimum is applied as 'not observable'; the supporting split puts cases with |forecast| above the median in the upper half and the rest in the lower half; the t clusters deviations by UTC day with a G/(G-1) correction.
- Size: unusual move +0.57 % (t 1.05, the cases of one day together: 272 days) per case over 5 bars, 0.031 of the coin's usual move (11.99 %); normal drift in its direction -0.58 %, total -0.01 %; 333 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.052 (not below 1), 272 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-01.b1_tested-low-breaks-when-falling_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-01.b1_tested-low-breaks-when-falling_1d`
Measure: `measure.py`
