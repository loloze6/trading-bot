---
plan: 031-02.b1.g2.b3_next-day-rebound-after-falls_1d
idea: 031-02.b1.g2.b3_next-day-rebound-after-falls
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: timing gain before costs on forecast>0 bars (position x (next-day return - coin mean)), summed per day across coins, mean over days: 0.00498551; t of the mean over days: 1.15281 (threshold: confirm: mean > 0 with t >= 2 and check passes; reject: mean < 0 with t <= -2 and top-minus-bottom < 0)
- Supporting check: mean next-day excess return, top third minus bottom third by forecast: 0.00466422, passed: True
- Counts: distinct days with forecast > 0: 3243, bars with forecast > 0: 27099, bars per third: 9033
- Decided by: Inconclusive rule: the t of the daily timing gain lies between -2 and 2.
- Reading: Days are UTC calendar dates of the bar's timestamp; the 300-day minimum counts distinct dates of forecast>0 bars with a valid next-day return inside their window; thirds are the n//3 highest and n//3 lowest forecast>0 bars pooled across coins after a stable sort by forecast; the excess return removes the coin's mean daily return over all its windows.
- Size: unusual move +0.07 % (t 0.55, the cases of one day together: 2651 days) per case over 1 bars, 0.012 of the coin's usual move (5.36 %); normal drift in its direction +0.13 %, total +0.19 %; 17481 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.153 (not below 1), 3243 cases (30 needed)
Plan: `steps_cards/03_test_plan/night6_streak_run/plans/031-02.b1.g2.b3_next-day-rebound-after-falls_1d.md`
Record: `steps_cards/04_backtest/night6_streak_run/common/backtests/031-02.b1.g2.b3_next-day-rebound-after-falls_1d`
Measure: `measure.py`
