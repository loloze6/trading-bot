---
plan: 067-01.b1.g1.b2_choppy-calm-fall-continues_1d
idea: 067-01.b1.g1.b2_choppy-calm-fall-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1053 of 1053; 90 % needed).
Evidence:
- Main measure: clustered-by-day OLS slope of 10-bar forward excess return on forecast (short grid bars): -0.00285805; slope t, clustered by day: -1.78851 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: mean short-side excess return (-fwd + coin mean 10-bar return) > 0: 0.0238292, passed: True
- Counts: independent cases: 104, distinct days: 61
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -1.789 (below 1), 104 cases (30 needed).
- Reading: Coin mean 10-bar return is taken on the 0,10,20,... grid of all its windows pooled; the slope's t uses an OLS with intercept and a CR1 cluster-robust standard error clustered on the UTC day of the bar; independent cases are grid bars with forecast < 0 and a 10-bar forward return inside the window; the plan's minimum case counts are treated as 'not observable' as the workflow requires.
- Size: unusual move +2.46 % (t 2.28, the cases of one day together: 122 days) per case over 10 bars, 0.176 of the coin's usual move (14.55 %); normal drift in its direction -0.57 %, total +1.88 %; 149 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -1.789 (below 1), 104 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/067-01.b1.g1.b2_choppy-calm-fall-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/067-01.b1.g1.b2_choppy-calm-fall-continues_1d`
Measure: `measure.py`
