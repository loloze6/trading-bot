---
plan: 114-01_young-fall-keeps-falling_1d
idea: 114-01_young-fall-keeps-falling
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (9030 of 9030; 90 % needed).
Evidence:
- Main measure: slope of the 20-bar excess return on the forecast (falling-regime grid cases): -0.00307429; slope t, clustered by day: -0.606954 (threshold: confirm: slope > 0 with t >= 2 on >= 100 cases; reject: slope < 0 with t <= -2 on >= 100 cases)
- Supporting check: none
- Counts: grid cases in the falling regime: 421, days: 112, active bars: 9030
- Decided by: The slope's t is between -2 and 2 on at least 100 cases. No effect (common/verdicts.md): t in the idea's direction -0.607 (below 1), 421 cases (30 needed).
- Reading: Situation = bars where the recorded raw age (fall_age) is negative, meaning the close is below its 200-day mean; the expected side is the sign of the rebuilt centred forecast (fall_age after transforms + offset after transforms) / 2: short when younger than usual, long when older, and bars within 0.5 point of zero count as agreeing; the regime is left out of this check; cases are grid bars 0, 20, 40, ... of each window with regime_trend 'falling', forecast not 0 and a 20-bar forward return inside the window; the coin's mean 20-bar return is taken over all its windows' grid bars; the slope's t is an OLS slope t with standard errors clustered by UTC day (cases on the same day have their score contributions summed), with a G/(G-1)*(n-1)/(n-2) small-sample correction.
- Size: unusual move +0.94 % (t 0.54, the cases of one day together: 124 days) per case over 20 bars, 0.027 of the coin's usual move (21.65 %); normal drift in its direction -0.59 %, total +0.36 %; 167 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.607 (below 1), 421 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-01_young-fall-keeps-falling_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-01_young-fall-keeps-falling_1d`
Measure: `measure.py`
