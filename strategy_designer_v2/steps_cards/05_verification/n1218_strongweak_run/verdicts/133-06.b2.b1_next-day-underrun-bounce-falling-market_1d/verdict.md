---
plan: 133-06.b2.b1_next-day-underrun-bounce-falling-market_1d
idea: 133-06.b2.b1_next-day-underrun-bounce-falling-market
fit: exact
status: inconclusive
---
Situation check: 98 % of the active bars match the plan's situation and side
Evidence:
- Main measure: position x (next-day return - coin mean daily return), summed per day, on forecast > 0 bars: 0.00441041; t of the mean over days: 1.78235 (threshold: confirm t >= 2 over >= 100 days with supporting check > 0; reject t <= -2 over >= 100 days)
- Supporting check: mean next-day excess return, top half of forecast minus bottom half: 0.00658391, passed: True
- Counts: days: 1702, cases: 7038
- Decided by: The t lies between -2 and 2.
- Reading: Position is postRebalance_current_allocation; the coin's mean daily return is the mean of all its within-window 1-day close-to-close returns; days are UTC calendar days of the bar timestamp; the top and bottom halves are the upper and lower floor(n/2) pooled cases sorted by forecast (middle case dropped when n is odd); the situation is read from the raw components (others' average = mkt - gap/11 < 0 and gap < 0), from prices where they are missing.
- Size: unusual move +0.26 % (t 1.61, the cases of one day together: 1570 days) per case over 1 bars, 0.046 of the coin's usual move (5.56 %); normal drift in its direction +0.12 %, total +0.38 %; 5732 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.782 (not below 1), 7038 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06.b2.b1_next-day-underrun-bounce-falling-market_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2.b1_next-day-underrun-bounce-falling-market_1d`
Measure: `measure.py`
