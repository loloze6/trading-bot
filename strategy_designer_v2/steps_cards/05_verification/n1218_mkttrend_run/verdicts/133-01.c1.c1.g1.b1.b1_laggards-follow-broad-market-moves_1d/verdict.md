---
plan: 133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves_1d
idea: 133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves
fit: exact
status: inconclusive
---
Situation check: 97 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (5834 of 5834; 90 % needed).
Evidence:
- Main measure: mean signed unusual 3-day move (net of coin drift) on bet-start cells: 0.00399417; t of the mean, cases summed per day: 1.50087 (threshold: confirm: t >= 2 with slope > 0; reject: t <= -2; otherwise inconclusive; minimum 200 cases over 60 distinct days)
- Supporting check: OLS slope of signed unusual move on |forecast|: -0.000305861, passed: False
- Counts: cases: 2385, distinct days: 1250
- Decided by: Inconclusive rule: the t of the mean signed unusual move lies between -2 and 2.
- Reading: A cell of each window's 3-bar grid (from its first row) is a case when a bet (forecast rise of >= 2 points on its side from its low since the last bet, from 0 after flat or side change) starts in it, taking the first such bet's bar and its simple return to 3 bars later inside the window, drift being the coin's mean non-overlapping 3-bar return over all its windows, and the minimum counts giving 'not observable' rather than the plan's 'inconclusive'.
- Size: unusual move +0.40 % (t 1.50, the cases of one day together: 1250 days) per case over 3 bars, 0.053 of the coin's usual move (9.04 %); normal drift in its direction +0.04 %, total +0.44 %; 2385 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.501 (not below 1), 2385 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1.c1.g1.b1.b1_laggards-follow-broad-market-moves_1d`
Measure: `measure.py`
