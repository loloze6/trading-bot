---
plan: 114-03.g2.b2_young-decline-bounce-five-days_1d
idea: 114-03.g2.b2_young-decline-bounce-five-days
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (4097 of 4097; 90 % needed).
Evidence:
- Main measure: OLS slope of 5-bar forward return minus coin holding mean on forecast, falling-regime grid cases pooled: -0.000275277; slope t, day-clustered SE: -0.566479 (threshold: confirm if slope t >= 2 and supporting check passes; reject if t <= -2; else inconclusive)
- Supporting check: mean 5-bar excess return on positive-forecast falling-regime grid cases > 0: -0.00223894, passed: False
- Counts: grid cases with a positive forecast: 798, falling-regime grid cases: 1756, days of the falling-regime grid cases: 460
- Decided by: The slope's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.566 (below 1), 460 cases (30 needed).
- Reading: Cases are falling-regime bars (regime_trend) at positions 0,5,10,... of each window with a 5-bar return inside it, holding is the coin's mean 5-bar grid return over all its windows, the slope is OLS with intercept and a day-clustered standard error (x-centred residual products summed per day, no small-sample factor), and the supporting check and the positive-forecast count use the same falling-regime grid cases.
- Size: unusual move -0.29 % (t -0.61, the cases of one day together: 452 days) per case over 5 bars, -0.032 of the coin's usual move (11.00 %); normal drift in its direction +0.46 %, total +0.17 %; 820 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.566 (below 1), 460 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g2.b2_young-decline-bounce-five-days_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g2.b2_young-decline-bounce-five-days_1d`
Measure: `measure.py`
