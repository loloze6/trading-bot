---
plan: 108-03_chop-gain-at-high-continues_1d
idea: 108-03_chop-gain-at-high-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (800 of 800; 90 % needed).
Evidence:
- Main measure: mean 5-bar forward return minus the coin's normal 5-bar drift, on cases: 0.0113003; t of the mean, cases of one day taken together: 0.988751 (threshold: confirm: mean > 0 with t >= 2, Spearman > 0, >= 30 cases; reject: mean < 0 with t <= -2, >= 30 cases)
- Supporting check: Spearman(forecast, excess return) > 0: -0.0223404, passed: False
- Counts: cases: 157, days: 120
- Decided by: The t of the mean excess return lies between -2 and 2, so the plan's rule is inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.989 (below 1), 157 cases (30 needed).
- Reading: Situation bars are those where the recorded raw component (or, where missing, the 20-day gain from closes) is > 0 on the long side; the drift is the coin's mean 5-bar return over the 5-bar grid of all its windows; cases are grid bars with forecast > 0, regime_trend 'choppy' and regime_agitation 'agitated' and a 5-bar return inside the window; the t sums the cases' deviations per UTC day (t = mean / (sqrt(sum of squared day sums) / n)).
- Size: unusual move +0.40 % (t 0.37, the cases of one day together: 118 days) per case over 5 bars, 0.037 of the coin's usual move (11.22 %); normal drift in its direction +0.99 %, total +1.38 %; 132 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.989 (below 1), 157 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/108-03_chop-gain-at-high-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/108-03_chop-gain-at-high-continues_1d`
Measure: `measure.py`
