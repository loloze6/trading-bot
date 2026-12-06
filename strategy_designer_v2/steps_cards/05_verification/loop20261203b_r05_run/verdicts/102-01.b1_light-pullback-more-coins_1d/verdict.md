---
plan: 102-01.b1_light-pullback-more-coins_1d
idea: 102-01.b1_light-pullback-more-coins
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1525 of 1525; 90 % needed).
Evidence:
- Main measure: Welch t of excess 5-bar return, light-volume (top third of positive forecasts) minus heavy-volume (raw < 0) pullbacks: -0.000918845; Welch t (day-clustered): -0.0700269 (threshold: confirm if t >= 2 with supporting check; reject if t <= -2; else inconclusive; at least 30 cases per group)
- Supporting check: mean excess 5-bar return of cases with forecast > 0: 0.00562624, passed: True
- Counts: light cases: 101, heavy cases: 168, light days: 76, heavy days: 115, positive-forecast cases: 303, all cases: 471
- Decided by: Welch t of light minus heavy is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.070 (below 1), 101 cases (30 needed).
- Reading: Situation = raw component recorded and not 0 (a pullback exists) with forecast > 0; light = positive-forecast cases with forecast at or above the 2/3 quantile of the positive forecasts of all cases pooled over coins; the coin's mean 5-bar return is over its grid bars of all windows and regimes; Welch t uses day-clustered standard errors (deviations from each group's mean summed per day); the minimum of 30 per group gives 'not observable'.
- Size: unusual move -0.18 % (t -0.39, the cases of one day together: 281 days) per case over 5 bars, -0.042 of the coin's usual move (10.58 %); normal drift in its direction +0.85 %, total +0.67 %; 368 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.070 (below 1), 101 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r05_run/plans/102-01.b1_light-pullback-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r05_run/backtests/102-01.b1_light-pullback-more-coins_1d`
Measure: `measure.py`
