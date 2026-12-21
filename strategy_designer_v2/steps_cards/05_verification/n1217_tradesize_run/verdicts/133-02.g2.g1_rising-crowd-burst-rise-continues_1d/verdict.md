---
plan: 133-02.g2.g1_rising-crowd-burst-rise-continues_1d
idea: 133-02.g2.g1_rising-crowd-burst-rise-continues
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (898 of 898; 90 % needed).
Evidence:
- Main measure: mean excess 10-bar return of cases over the coin's mean 10-bar return: 0.0639885; t of the mean, cases summed per day: 2.48904 (threshold: confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2; at least 30 cases on 30 distinct days)
- Supporting check: mean excess return above-median forecast minus below-median: 0.00712123, passed: True
- Counts: cases: 291, distinct days: 232
- Decided by: The mean excess 10-bar return is above 0 with t >= 2 and the supporting check passes.
- Reading: Situation checked on active bars where the 3-day return (from closes in the window) and the recorded count/size raw values (recomputed from trade_count and volume when missing) are all computable, expected side long; cases are all bets (forecast rises of >= 2 on its side) taken at the first bet of each 10-bar grid cell of each window, not filtered on regime_trend since the criterion does not ask it; the coin's mean 10-bar return is taken on the same non-overlapping grid over all its windows; the t uses per-day summed deviations (clustered standard error); the supporting check compares cases strictly above vs strictly below the median forecast.
- Size: unusual move +6.40 % (t 2.49, the cases of one day together: 232 days) per case over 10 bars, 0.281 of the coin's usual move (17.08 %); normal drift in its direction +1.38 %, total +7.78 %; 291 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.02575 on the check half (2022 onward) against +0.06399 on every window
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02.g2.g1_rising-crowd-burst-rise-continues_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02.g2.g1_rising-crowd-burst-rise-continues_1d`
Measure: `measure.py`
