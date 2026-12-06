---
plan: 064-01.g2.c1.c2.c1_volume-swell-fades-ten-days_1d
idea: 064-01.g2.c1.c2.c1_volume-swell-fades-ten-days
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3795 of 3795; 90 % needed).
Evidence:
- Main measure: t of mean of forecast/10 x (10-bar return minus coin's mean 10-bar return): 0.0113077; t of the mean: 1.03453 (threshold: confirm if t >= 2 with positive mean (and supporting difference > 0); reject if t <= -2)
- Supporting check: mean 10-bar excess return, positive-forecast cases minus negative-forecast cases (Welch t) (Welch t = 1.352): 0.0251634, passed: True
- Counts: grid cases with a nonzero forecast: 371, cases with a positive forecast: 231, cases with a negative forecast: 140
- Decided by: The main measure's t lies between -2 and 2.
- Reading: Situation = bars where the raw volume ratio (recorded last_history_value, recomputed from volume inside the window when not recorded) differs from 1, side short when above 1 and long when below; active bars without a computable ratio are left out of the agreement; the coin's mean 10-bar return is taken on the same 0,10,20,... grid over all its windows; the supporting check passes when the difference (and so its Welch t) is above 0; the minimum counts (30 cases, 10 per side) are treated as observability minimums.
- Size: unusual move -1.07 % (t -1.04, the cases of one day together: 222 days) per case over 10 bars, -0.083 of the coin's usual move (15.04 %); normal drift in its direction +0.19 %, total -0.88 %; 268 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.035 (not below 1), 140 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c2.c1_volume-swell-fades-ten-days_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c2.c1_volume-swell-fades-ten-days_1d`
Measure: `measure.py`
