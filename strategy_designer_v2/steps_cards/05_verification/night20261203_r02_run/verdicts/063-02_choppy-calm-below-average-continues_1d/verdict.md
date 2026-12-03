---
plan: 063-02_choppy-calm-below-average-continues_1d
idea: 063-02_choppy-calm-below-average-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1178 of 1178; 90 % needed).
Evidence:
- Main measure: OLS slope of the 10-bar excess return on the forecast (regime bars with forecast < 0, non-overlapping 10-bar grid): -0.00132448; OLS slope t: -0.804159 (threshold: confirm: slope t >= 2 with deepest-third mean excess return < 0; reject: slope t <= -2)
- Supporting check: mean 10-bar excess return of the deepest third of forecasts below 0: -0.0178289, passed: True
- Counts: independent cases (grid bars in the regime with forecast < 0): 116
- Decided by: The slope's t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.804 (below 1), 116 cases (30 needed).
- Reading: Cases pooled over all coins and windows on each window's grid 0,10,20,... (a grid bar without a close 10 bars later in the same window is dropped); the coin's mean 10-bar return is taken over all its grid bars in all windows; the deepest third is the floor(n/3) most negative forecasts; the plan's 'fewer than 50 cases' is reported as not observable.
- Size: unusual move +1.16 % (t 1.03, the cases of one day together: 131 days) per case over 10 bars, 0.088 of the coin's usual move (14.55 %); normal drift in its direction -0.54 %, total +0.62 %; 169 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.804 (below 1), 116 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/063-02_choppy-calm-below-average-continues_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/063-02_choppy-calm-below-average-continues_1d`
Measure: `measure.py`
