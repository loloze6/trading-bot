---
plan: 041-01.b1_agitated-fall-swing-scaled-bounce_1d
idea: 041-01.b1_agitated-fall-swing-scaled-bounce
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1206 of 1206; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean next-day excess return on regime bars with forecast > 0: 0.0022097; t of the weighted mean, cases of one day summed: 0.876148 (threshold: confirm: above 0 with t >= 2 and check passing; reject: below 0 with t <= -2)
- Supporting check: top third minus bottom third mean next-day excess return: 0.00505564, passed: True
- Counts: distinct days with forecast > 0 in the regime: 576, cases: 1187
- Decided by: The t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.876 (below 1), 1187 cases (30 needed).
- Reading: Cases are regime bars (regime_trend falling and regime_agitation agitated) with forecast > 0 and a next close in the same window, the minimum of 30 days is counted on these cases, the weighted mean's t uses a day-clustered standard error (forecast-weighted deviations summed per UTC day, with n/(n-1) correction), and the thirds are the floor(n/3) smallest and largest forecasts with unweighted mean excess returns.
- Size: unusual move +0.02 % (t 0.09, the cases of one day together: 419 days) per case over 1 bars, 0.004 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.12 %; 781 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.876 (below 1), 1187 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/041-01.b1_agitated-fall-swing-scaled-bounce_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/041-01.b1_agitated-fall-swing-scaled-bounce_1d`
Measure: `measure.py`
