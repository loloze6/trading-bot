---
plan: 077-01.g1_choppy-agitated-wide-high-close-fade_1d
idea: 077-01.g1_choppy-agitated-wide-high-close-fade
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (310 of 310; 90 % needed).
Evidence:
- Main measure: mean short 1-bar gain against the coin's drift on forecast <= -2: 0.00461063; by-day t of the mean: 1.12604 (threshold: confirm: mean > 0 with by-day t >= 2 and check passes; reject: mean < 0 with by-day t <= -2)
- Supporting check: mean short gain, upper minus lower half of |forecast|: 0.00371862, passed: True
- Counts: case days: 224, cases: 294
- Decided by: The by-day t lies between -2 and 2, which the plan rules inconclusive.
- Reading: Wide is the day's relative range (high-low)/close above its 30-bar mean including the day, computed inside each window (the detector's 'mean_reversion' regime is used on the first 29 bars where it cannot be computed), the high close is the high_close raw value > 0 (prices when missing); cases are bars with forecast <= -2 with a next close in the same window, the supporting split puts |forecast| above the median in the upper half and the rest in the lower, and fewer than 100 case days is 'not observable'.
- Size: unusual move +0.45 % (t 1.01, the cases of one day together: 195 days) per case over 1 bars, 0.088 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total +0.30 %; 253 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.126 (not below 1), 224 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/077-01.g1_choppy-agitated-wide-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/077-01.g1_choppy-agitated-wide-high-close-fade_1d`
Measure: `measure.py`
