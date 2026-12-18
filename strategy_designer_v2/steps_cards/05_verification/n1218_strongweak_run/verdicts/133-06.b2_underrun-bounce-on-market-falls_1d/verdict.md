---
plan: 133-06.b2_underrun-bounce-on-market-falls_1d
idea: 133-06.b2_underrun-bounce-on-market-falls
fit: adapted
status: inconclusive
---
Situation check: 98 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean 2-bar excess return over holding the coin, cases with forecast > 0: 0.00340022; t of the mean, cases of one day taken together: 1.08464 (threshold: confirm: t >= 2 and supporting check passes; reject: t <= -2; else inconclusive; minimum 50 cases over at least 30 distinct days)
- Supporting check: mean excess of top-half forecast cases minus bottom-half: 0.00478976, passed: True
- Counts: cases: 3482, distinct days: 850
- Decided by: The t of the mean excess return lies between -2 and 2.
- Reading: Cases are bars at grid positions 0, 2, 4, ... of each window with forecast > 0 and a close two bars later in the same window, the holding drift is the coin's mean 2-bar return on that same grid over all its windows, the day t sums deviations per UTC calendar day with a G/(G-1) correction, and the top half is the cases with forecast strictly above the cases' median (the rest bottom half).
- Size: unusual move +0.20 % (t 0.87, the cases of one day together: 1548 days) per case over 2 bars, 0.024 of the coin's usual move (7.59 %); normal drift in its direction +0.23 %, total +0.43 %; 5383 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.085 (not below 1), 3482 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-06.b2_underrun-bounce-on-market-falls_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-06.b2_underrun-bounce-on-market-falls_1d`
Measure: `measure.py`
