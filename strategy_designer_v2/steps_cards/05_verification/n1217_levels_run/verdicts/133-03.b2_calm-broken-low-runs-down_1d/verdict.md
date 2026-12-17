---
plan: 133-03.b2_calm-broken-low-runs-down_1d
idea: 133-03.b2_calm-broken-low-runs-down
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (2250 of 2250; 90 % needed).
Evidence:
- Main measure: mean excess 10-bar fall after short bets (return minus coin's mean 10-bar return, sign flipped): 0.0116781; t of the mean, same-day cases together: 1.32281 (threshold: confirm t >= 2 with larger-|forecast| half falling more; reject t <= -2; at least 30 cases)
- Supporting check: larger-|forecast| half minus smaller half, mean excess fall: 0.00369823, passed: True
- Counts: cases: 357, days: 280
- Decided by: The t of the mean excess fall lies between -2 and 2.
- Reading: Situation rebuilt from prices as the swing-low cluster (2-bar pivots, +/-2 % of the lowest swing low at or above the close, bars t-90..t-1) holding >= 3 lows, falling back to the recorded raw break_depth (present and >= 0) on bars with under 90 bars of window history; cases are the first short bet per 10-bar grid cell of each window, the larger half is |forecast| strictly above the median and the smaller half the rest, and the plan's 'fewer than 30 cases' is treated as the minimum count (not observable).
- Size: unusual move +1.17 % (t 1.33, the cases of one day together: 280 days) per case over 10 bars, 0.075 of the coin's usual move (16.70 %); normal drift in its direction -0.77 %, total +0.40 %; 357 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.323 (not below 1), 357 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_levels_run/plans/133-03.b2_calm-broken-low-runs-down_1d.md`
Record: `steps_cards/04_backtest/n1217_levels_run/backtests/133-03.b2_calm-broken-low-runs-down_1d`
Measure: `measure.py`
