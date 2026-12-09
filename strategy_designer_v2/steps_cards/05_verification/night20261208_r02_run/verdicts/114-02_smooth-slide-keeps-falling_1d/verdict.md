---
plan: 114-02_smooth-slide-keeps-falling_1d
idea: 114-02_smooth-slide-keeps-falling
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean of drift-removed 14-bar short-side return x |forecast|/10 on negative-forecast grid cells: 0.0122612; t of the mean, cases of one day summed: 1.09696 (threshold: t >= 2 with supporting check confirms; t <= -2 rejects; otherwise inconclusive)
- Supporting check: short-side excess return, larger |forecast| half minus smaller half: -0.0108912, passed: False
- Counts: negative-forecast grid cells: 1105, distinct days: 207
- Decided by: The main measure's t lies between -2 and 2, which decides nothing.
- Reading: The cell's drift-removed return is taken in the forecast's (short) direction before multiplying by -forecast/10, so that a positive t means continuation as the confirm rule states; the drift is the coin's mean over all its 14-bar grid cells in all windows; the larger half is |forecast| strictly above the median, ties at the median go to the smaller half; a cell needs its close 14 bars later inside the window.
- Size: unusual move +1.60 % (t 2.00, the cases of one day together: 627 days) per case over 14 bars, 0.063 of the coin's usual move (20.26 %); normal drift in its direction -2.36 %, total -0.75 %; 1169 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.097 (not below 1), 207 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r02_run/plans/114-02_smooth-slide-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/night20261208_r02_run/backtests/114-02_smooth-slide-keeps-falling_1d`
Measure: `measure.py`
