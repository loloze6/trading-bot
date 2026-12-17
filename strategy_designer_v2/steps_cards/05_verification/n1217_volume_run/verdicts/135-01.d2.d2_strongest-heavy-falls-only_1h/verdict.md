---
plan: 135-01.d2.d2_strongest-heavy-falls-only_1h
idea: 135-01.d2.d2_strongest-heavy-falls-only
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (25718 of 25718; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 48-bar return over the coin's mean 48-bar return: 0.0344335; t of the weighted mean, cases of one day taken together: 2.54887 (threshold: confirm: > 0 with t >= 2 (and top-minus-bottom third > 0); reject: < 0 with t <= -2)
- Supporting check: top third minus bottom third by forecast, mean excess 48-bar return: 0.0295501, passed: True
- Counts: cases: 553, distinct days: 265
- Decided by: The weighted mean excess return is > 0 with t >= 2 and the top-minus-bottom third difference is > 0.
- Reading: Cases are grid bars (0, 48, 96, ... per window) with forecast > 0 and regime_trend 'falling' and regime_agitation 'agitated'; the coin's mean is over all its grid 48-bar returns; the t sums weighted deviations per UTC day (cluster-robust); thirds are the n//3 cases with the largest and smallest forecasts, compared by unweighted mean excess.
- Size: unusual move +0.70 % (t 1.35, the cases of one day together: 308 days) per case over 48 bars, 0.087 of the coin's usual move (7.27 %); normal drift in its direction +0.18 %, total +0.88 %; 600 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.03332 on the check half (2022 onward) against +0.03443 on every window
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/135-01.d2.d2_strongest-heavy-falls-only_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/135-01.d2.d2_strongest-heavy-falls-only_1h`
Measure: `measure.py`
