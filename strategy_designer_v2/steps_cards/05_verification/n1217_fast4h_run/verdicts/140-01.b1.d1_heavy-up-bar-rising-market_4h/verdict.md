---
plan: 140-01.b1.d1_heavy-up-bar-rising-market_4h
idea: 140-01.b1.d1_heavy-up-bar-rising-market
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising (5561 of 5561; 90 % needed).
Evidence:
- Main measure: mean unusual 6-bar move of the cases (long), day-pooled t: 0.004009; t of the mean, cases of one day pooled: 2.09647 (threshold: confirm: mean > 0 with t >= 2 and supporting check > 0; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move above-median forecast minus at-or-below-median: 0.00638175, passed: True
- Counts: cases: 3609, distinct days: 1736
- Decided by: Confirmed on every window, but the main measure points the other way on the check half (2022 onward), the years step 7 does not explore: main measure -0.0002533 on the check half (2022 onward) against +0.004009 on every window.
- Reading: Cases are the bets (long forecast rising at least 2 points from its low since the last bet, or from 0 after a flat), first per 6-bar grid cell of each window, kept only on bars whose regime_trend is 'rising' since the plan's book is flat outside it; the day-pooled t uses per-day sums of deviations with a D/(D-1) correction; heavy volume uses the recorded vol_log raw value (recomputed from prices where missing).
- Size: unusual move +0.40 % (t 2.10, the cases of one day together: 1736 days) per case over 6 bars, 0.053 of the coin's usual move (5.35 %); normal drift in its direction +0.19 %, total +0.59 %; 3609 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): disagrees: main measure -0.0002533 on the check half (2022 onward) against +0.004009 on every window
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.096 (not below 1), 3609 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/140-01.b1.d1_heavy-up-bar-rising-market_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/140-01.b1.d1_heavy-up-bar-rising-market_4h`
Measure: `measure.py`
