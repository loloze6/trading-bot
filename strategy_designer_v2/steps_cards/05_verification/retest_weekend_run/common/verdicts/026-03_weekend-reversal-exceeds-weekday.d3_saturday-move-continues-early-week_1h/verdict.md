---
plan: 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h
idea: 026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week
fit: exact
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of 48-bar excess return on forecast, pooled: 0.00065061; OLS slope t: 5.1083 (threshold: confirm: slope > 0 with t >= 2 and supporting mean > 0; reject: slope < 0 with t <= -2)
- Supporting check: mean of sign(forecast) x (48-bar return - coin mean 48-bar return): 0.0044554, passed: True
- Counts: cases: 3756, cases_AAVEUSD: 192, cases_ADAUSD: 261, cases_AVAXUSD: 151, cases_BTCUSD: 390, cases_DOGEUSD: 222, cases_ETHUSD: 405, cases_INJUSD: 152, cases_LTCUSD: 376, cases_NEARUSD: 119, cases_ONDOUSD: 59, cases_SUIUSD: 99, cases_TAOUSD: 39, cases_TRXUSD: 233, cases_XMRUSD: 380, cases_XRPUSD: 314, cases_ZECUSD: 364
- Decided by: The slope is positive with t >= 2 and the supporting mean is above 0 (confirm rule).
- Reading: Situation bars are those whose next bar starts Monday 00:00 UTC, with the expected side from the sign of the recorded raw Saturday return (prices at Saturday/Friday 23:00 bars when missing); 48-bar returns are by row position within a window, the coin's mean 48-bar return is taken on the non-overlapping grid 0, 48, 96, ... of all its windows, cases are trending bars with |forecast| >= 2 and a full 48-bar return in the window, and the slope's t is the ordinary OLS t.
- Size: unusual move +0.44 % (t 1.88, the cases of one day together: 542 days) per case over 48 bars, 0.065 of the coin's usual move (7.41 %); normal drift in its direction +0.05 %, total +0.49 %; 3744 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/retest_weekend_run/plans/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h.md`
Record: `steps_cards/04_backtest/retest_weekend_run/common/backtests/026-03_weekend-reversal-exceeds-weekday.d3_saturday-move-continues-early-week_1h`
Measure: `measure.py`
