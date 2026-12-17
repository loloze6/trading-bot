---
plan: 133-01_much-tested-low-gives-way_1d
idea: 133-01_much-tested-low-gives-way
fit: adapted
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-bar move, signed short: 0.00454994; t of the mean, same-day cases summed: 1.19093 (threshold: mean > 0 with t >= 2 and supporting check passed confirms; mean < 0 with t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean unusual move, upper minus lower half of tested_low raw value: -0.00682993, passed: False
- Counts: cases: 870, days: 635
- Decided by: the t of the mean unusual move lies between -2 and 2, which the plan calls inconclusive
- Reading: situation recomputed from prices (swing low = low that is the minimum of the 5 bars centred on it, confirmed 2 bars later, within the last 90 bars; 'within 2 %' relative to the close for the touch and to the nearest swing low at or under the close for the cluster), judged on active bars with a full 90-bar lookback inside their window (all active bars if none); cases are short-forecast rises of >= 2 points from the lowest short level since the last rise (reset at flat or long), the first per 5-bar cell of each window counted from its first row, dropped when 5 bars do not remain in the window; the median split puts values above the median in the upper half and the rest in the lower half; the plan's 30-case minimum, when unmet, gives 'not observable'.
- Size: unusual move +0.45 % (t 1.19, the cases of one day together: 635 days) per case over 5 bars, 0.028 of the coin's usual move (11.99 %); normal drift in its direction -0.61 %, total -0.16 %; 870 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.191 (not below 1), 870 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-01_much-tested-low-gives-way_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-01_much-tested-low-gives-way_1d`
Measure: `measure.py`
