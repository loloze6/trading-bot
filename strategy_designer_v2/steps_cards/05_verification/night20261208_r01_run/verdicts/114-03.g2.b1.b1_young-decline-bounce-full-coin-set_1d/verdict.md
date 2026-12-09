---
plan: 114-03.g2.b1.b1_young-decline-bounce-full-coin-set_1d
idea: 114-03.g2.b1.b1_young-decline-bounce-full-coin-set
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (9025 of 9025; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (10-bar forward return - coin's mean 10-bar return), falling-regime grid cases: 0.000502484; t of the mean, same-day cases summed: 0.845108 (threshold: confirm: mean > 0 with t >= 2.0 and supporting check passing; reject: mean < 0 with t <= -2.0)
- Supporting check: top third minus bottom third of |forecast|, excess return in forecast direction: 0.0193476, passed: True
- Counts: independent cases (grid cells): 859, distinct days: 226
- Decided by: The t of the main mean lies between -2.0 and 2.0. No effect (common/verdicts.md): t in the idea's direction +0.845 (below 1), 859 cases (30 needed).
- Reading: Situation check: an active bar agrees when the recorded raw component value has the forecast's sign and, where the 10-bar return is readable inside the window, the 10-bar return's sign (the falling state itself is the regime, checked by code); cases are grid bars (positions 0, 10, 20, ... of each window) with regime_trend 'falling', a non-zero forecast and a forward close inside the window, the coin's mean is over its non-overlapping 10-bar grid returns of all windows, the t uses case deviations summed per UTC day (clustered, D/(D-1) correction), the thirds are n//3 cases each by |forecast|, and the plan's minimum counts give 'not observable'.
- Size: unusual move +0.24 % (t 0.21, the cases of one day together: 94 days) per case over 10 bars, 0.010 of the coin's usual move (14.50 %); normal drift in its direction +0.05 %, total +0.28 %; 110 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.845 (below 1), 859 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/114-03.g2.b1.b1_young-decline-bounce-full-coin-set_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/114-03.g2.b1.b1_young-decline-bounce-full-coin-set_1d`
Measure: `measure.py`
