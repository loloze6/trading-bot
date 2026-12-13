---
plan: 101-02_slip-from-high-staged-slide_1d
idea: 101-02_slip-from-high-staged-slide
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (3342 of 3342; 90 % needed).
Evidence:
- Main measure: OLS slope of excess day-5-to-day-20 return on the slip forecast: 0.00253452; OLS slope t: 1.32289 (threshold: slope > 0 with t >= 2 confirms (with check); slope < 0 with t <= -2 rejects; |t| < 2 inconclusive)
- Supporting check: mean excess return, deepest third minus shallowest third of slips: -0.0606758, passed: True
- Counts: grid cases: 188
- Decided by: Slope with |t| < 2: inconclusive rule met.
- Reading: Situation for the check = raw slip (last_history_value, or its sign recomputed from in-window closes where missing) strictly below 0 with a negative forecast, regime left to the record's columns; the coin's mean 15-day return is taken on a non-overlapping 15-bar grid over all its windows; cases are rising+calm bars at positions 0,20,40,... of each window with close[t+20] inside the window; a missing post_pipeline_value is rebuilt from in-window prices; thirds are the n//3 lowest and n//3 highest forecasts by stable sort; the plan's 'fewer than 40 grid cases' is applied as a minimum count (not observable).
- Size: unusual move -0.43 % (t -0.21, the cases of one day together: 159 days) per case over 20 bars, 0.003 of the coin's usual move (26.01 %); normal drift in its direction -3.40 %, total -3.83 %; 229 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.323 (not below 1), 188 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/101-02_slip-from-high-staged-slide_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/101-02_slip-from-high-staged-slide_1d`
Measure: `measure.py`
