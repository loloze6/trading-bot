---
plan: 133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins_1d
idea: 133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (5834 of 5834; 90 % needed).
Evidence:
- Main measure: mean signed 3-bar forward return minus coin's holding mean, on nonzero-forecast grid bars: 0.00675212; t of the mean, same-day cases summed: 1.86282 (threshold: confirm: mean > 0 with t >= 2 (and supporting mean > 0); reject: mean < 0 with t <= -2)
- Supporting check: mean signed 3-bar log move of coin minus other coins' average: 0.000720006, passed: True
- Counts: cases: 1937, distinct days: 843
- Decided by: The main t is between -2 and 2.
- Reading: Coins' 3-bar moves are log moves within a window (bars without 3 prior bars in the window are left out of the situation check), the market move is the recorded market_move raw value (else the summed mean log move of the other_close coins), the t clusters cases by UTC day (day sums of deviations, D/(D-1) correction), and the plan's 'fewer than 100 cases or 50 days' is reported as not observable.
- Size: unusual move +0.40 % (t 1.50, the cases of one day together: 1250 days) per case over 3 bars, 0.053 of the coin's usual move (9.04 %); normal drift in its direction +0.04 %, total +0.44 %; 2385 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.863 (not below 1), 1937 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_mkttrend_run/plans/133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1218_mkttrend_run/backtests/133-01.c1.c1.g1.b1.b1.b1_laggards-follow-more-coins_1d`
Measure: `measure.py`
