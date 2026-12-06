---
plan: 040-01.b1_calm-downtrend-falls-more-coins_1d
idea: 040-01.b1_calm-downtrend-falls-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (3103 of 3103; 90 % needed).
Evidence:
- Main measure: mean short-direction excess 3-bar return (vs coin's mean 3-bar return) of in-regime forecast<0 cases: 0.000546823; t of the mean, cases of one day summed together: 0.145042 (threshold: confirm: mean > 0 with t >= 2 and slope > 0; reject: mean < 0 with t <= -2; else inconclusive)
- Supporting check: OLS slope of short-direction excess on abs(forecast): 0.000485222, passed: True
- Counts: independent case-days in the regime: 371, cases: 987
- Decided by: t lies between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.145 (below 1), 371 cases (30 needed).
- Reading: Cases are grid bars (positions 0,3,6,... of each window, with a full 3-bar forward return inside it) with forecast < 0 and regime_trend 'falling' and regime_agitation 'calm'; the coin's mean 3-bar return is over all its grid bars in all windows; the t uses deviations summed per UTC calendar day with a D/(D-1) correction; independent case-days are distinct UTC days holding at least one case.
- Size: unusual move +0.13 % (t 0.37, the cases of one day together: 516 days) per case over 3 bars, 0.016 of the coin's usual move (8.36 %); normal drift in its direction -0.21 %, total -0.08 %; 1083 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.145 (below 1), 371 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/040-01.b1_calm-downtrend-falls-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/040-01.b1_calm-downtrend-falls-more-coins_1d`
Measure: `measure.py`
