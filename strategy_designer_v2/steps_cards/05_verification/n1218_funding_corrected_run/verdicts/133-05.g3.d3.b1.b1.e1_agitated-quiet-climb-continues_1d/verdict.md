---
plan: 133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues_1d
idea: 133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in agitated (2215 of 2215; 90 % needed).
Evidence:
- Main measure: pooled slope of excess 5-bar return (in usual 5-bar moves) on the forecast at the bet bar: 0.00275819; slope t, cases of one day clustered (CR1): 0.191718 (threshold: confirm: slope > 0 with t >= 2; reject: slope < 0 with t <= -2; otherwise inconclusive)
- Supporting check: none
- Counts: cases: 949, distinct days: 567
- Decided by: Inconclusive rule met: day-clustered t = 0.19 lies between -2 and 2 (slope 0.0028). No effect (common/verdicts.md): t in the idea's direction +0.192 (below 1), 949 cases (30 needed).
- Reading: Situation = 20-bar close-to-close return > 0 and 1-bar return > 0, recomputed from closes inside each window, expected side long; active bars in a window's first 20 rows (where r20 cannot be computed without crossing into unrecorded warm-up) are left out of the agreement share; a bet is a rise of the positive forecast of at least 2 points from its lowest positive level since the last bet (from 0 after a flat); the case is the first bet of each 5-row grid cell counted from the window's first row, kept only if close[t+5] exists in the same window; cases are all bets (no extra regime filter, the forecast is already gated); the coin's mean and usual 5-bar move are the mean and std (ddof 1) of its non-overlapping 5-bar returns on the same grids over all its windows; the slope is OLS with intercept and its t uses day-clustered (CR1) standard errors; minimum counts not reached give 'not observable'.
- Size: unusual move -0.11 % (t -0.18, the cases of one day together: 567 days) per case over 5 bars, -0.009 of the coin's usual move (11.92 %); normal drift in its direction +0.57 %, total +0.46 %; 949 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.192 (below 1), 949 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_funding_corrected_run/plans/133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues_1d.md`
Record: `steps_cards/04_backtest/n1218_funding_corrected_run/backtests/133-05.g3.d3.b1.b1.e1_agitated-quiet-climb-continues_1d`
Measure: `measure.py`
