---
plan: 114-03.g1.b1_aged-downtrend-more-coins_1d
idea: 114-03.g1.b1_aged-downtrend-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (9030 of 9030; 90 % needed).
Evidence:
- Main measure: OLS slope t of 10-day excess return on forecast, falling-regime grid cases: 0.00110943; OLS slope t: 1.53616 (threshold: confirm: slope t >= 2 with at least 100 grid cases and the oldest third's mean excess return below the youngest third's; reject: slope t <= -2)
- Supporting check: oldest third minus youngest third mean 10-day excess return: -0.0194355, passed: True
- Counts: active bars: 9030, grid cases: 861
- Decided by: The slope's t lies between -2 and 2.
- Reading: Grid cases are the bars at positions 0, 10, 20, ... of each window with regime_trend 'falling' and a 10-bar forward close in the window, regressed with their recorded forecast (zero included); the coin's mean is over all its grid returns in all windows; thirds are n//3 cases sorted by forecast, the most negative being the oldest.
- Size: unusual move -0.70 % (t -0.68, the cases of one day together: 281 days) per case over 10 bars, -0.038 of the coin's usual move (14.50 %); normal drift in its direction -0.70 %, total -1.40 %; 376 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.536 (not below 1), 861 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g1.b1_aged-downtrend-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g1.b1_aged-downtrend-more-coins_1d`
Measure: `measure.py`
