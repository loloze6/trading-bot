---
plan: 107-01.e1.e1_calm-rise-near-recent-high_1d
idea: 107-01.e1.e1_calm-rise-near-recent-high
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (5068 of 5068; 90 % needed).
Evidence:
- Main measure: OLS slope of 10-bar excess forward return on forecast (rising calm, forecast > 0, non-overlapping grid): 0.0034411; OLS slope t: 2.93912 (threshold: confirm: slope > 0 with t >= 2 (and top-minus-bottom third > 0); reject: slope < 0 with t <= -2; at least 60 grid cases)
- Supporting check: top-third minus bottom-third mean excess 10-bar return (Welch t 1.809): 0.0357424, passed: True
- Counts: grid cases in the regime: 482, top third cases: 160, bottom third cases: 160
- Decided by: The slope is above 0 with t >= 2 and the top-third minus bottom-third difference is above 0.
- Reading: Situation taken as every bar with a defined 20-day closing-high proximity on the long side; regime = regime_trend 'rising' and regime_agitation 'calm'; grid = positions 0,10,20,... of each window with the forward close inside the window; thirds = floor(n/3) lowest and highest forecasts after a stable sort; the plan's 60-case minimum, when not reached, gives 'not observable'.
- Size: unusual move +0.64 % (t 0.62, the cases of one day together: 300 days) per case over 10 bars, 0.036 of the coin's usual move (16.68 %); normal drift in its direction +1.51 %, total +2.15 %; 441 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/loop20261206_r02_run/plans/107-01.e1.e1_calm-rise-near-recent-high_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r02_run/common/backtests/107-01.e1.e1_calm-rise-near-recent-high_1d`
Measure: `measure.py`
