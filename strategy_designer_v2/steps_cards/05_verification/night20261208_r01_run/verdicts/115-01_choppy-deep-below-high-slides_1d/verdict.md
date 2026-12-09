---
plan: 115-01_choppy-deep-below-high-slides_1d
idea: 115-01_choppy-deep-below-high-slides
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (6252 of 6252; 90 % needed).
Evidence:
- Main measure: mean short-direction 10-bar excess return over coin drift, deepest fifth (choppy, forecast < 0): 0.00876226; t of the mean, same-day cases summed: 0.48095 (threshold: mean > 0 with t >= 2 (and check passes) to confirm; mean < 0 with t <= -2 to reject)
- Supporting check: excess return deepest fifth minus shallower half: -0.00176114, passed: False
- Counts: independent days among deepest-fifth cases: 59, deepest-fifth cases: 121, all cases: 604, shallower-half cases: 302
- Decided by: The main measure's t lies between -2 and 2 (or its sign disagrees with it), meeting neither rule. No effect (common/verdicts.md): t in the idea's direction +0.481 (below 1), 59 cases (30 needed).
- Reading: Situation = raw 30-day closing-high distance below 0 (close under its 30-day high) with a short forecast, the recorded raw value used and recomputed from the window's closes where missing; cases are pooled over all coins and windows, the deepest fifth is the ceil(n/5) most negative forecasts and the shallower half the floor(n/2) forecasts nearest zero (stable sort), the coin's drift is the mean 10-bar return over all its windows' grid bars, the t sums deviations per UTC day, and the plan's minimum of 30 independent days is applied as 'not observable'.
- Size: unusual move -0.67 % (t -0.77, the cases of one day together: 310 days) per case over 10 bars, -0.050 of the coin's usual move (16.53 %); normal drift in its direction -1.49 %, total -2.16 %; 443 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.481 (below 1), 59 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/115-01_choppy-deep-below-high-slides_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/115-01_choppy-deep-below-high-slides_1d`
Measure: `measure.py`
