---
plan: 108-01_chop-twenty-day-gain-continues_1d
idea: 108-01_chop-twenty-day-gain-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (800 of 800; 90 % needed).
Evidence:
- Main measure: t of the slope of drift-removed 5-bar forward return on forecast (in-regime grid, same-day cases pooled): 0.922065; OLS slope t, day-clustered: 0.922065 (threshold: t >= 2 (with supporting mean > 0) confirms; t <= -2 rejects; at least 30 grid cases with forecast > 0)
- Supporting check: mean drift-removed 5-bar return over in-regime grid cases with forecast > 0: 0.0113003, passed: True
- Counts: grid cases with forecast > 0 inside the regime: 157, days of those cases: 120, in-regime grid cases in the regression: 384, days in the regression: 240
- Decided by: The slope's t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.922 (below 1), 120 cases (30 needed).
- Reading: Situation = recorded raw 20-bar gain > 0 with forecast > 0 (prices used only where the raw value is missing); the coin's drift is the mean 5-bar return on the non-overlapping grid of all its windows (all bars); in-regime means regime_trend == 'choppy' and regime_agitation == 'agitated'; the regression uses all in-regime grid cases (forecast zero included) and 'same-day cases pooled' is read as a day-clustered standard error of the OLS slope.
- Size: unusual move -0.26 % (t -0.27, the cases of one day together: 136 days) per case over 5 bars, -0.016 of the coin's usual move (11.22 %); normal drift in its direction +1.02 %, total +0.77 %; 154 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.922 (below 1), 120 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/108-01_chop-twenty-day-gain-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/108-01_chop-twenty-day-gain-continues_1d`
Measure: `measure.py`
