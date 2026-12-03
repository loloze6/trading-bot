---
plan: 047-03.e1_sharp-fall-next-day-rebound_1d
idea: 047-03.e1_sharp-fall-next-day-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1204 of 1204; 90 % needed).
Evidence:
- Main measure: mean excess next-day return on forecast >= 10 bars in the falling agitated regime: 0.00239656; t of the mean, cases of one day taken together: 0.826123 (threshold: mean > 0 with t >= 2 to confirm, mean < 0 with t <= -2 to reject, over at least 30 days)
- Supporting check: mean excess next-day return, forecast >= 10 minus 0 < forecast < 2, in the regime: 0.00383146, passed: True
- Counts: days with a forecast >= 10 case: 278, forecast >= 10 cases: 504, 0 < forecast < 2 cases: 446
- Decided by: The main measure's t lies between -2 and 2 (the inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.826 (below 1), 278 cases (30 needed).
- Reading: The situation is a down day (the recorded raw fall-in-ranges value > 0, recomputed from prices only where not recorded) on the long side; the coin's mean daily return is the mean of every bar's next-row return over all its windows; 'in the regime' is regime_trend == 'falling' and regime_agitation == 'agitated'; the day-clustered t sums the cases' deviations per UTC day with a G/(G-1) correction; a missing small-fall group makes the supporting check fail.
- Size: unusual move +0.12 % (t 0.41, the cases of one day together: 326 days) per case over 1 bars, 0.021 of the coin's usual move (4.73 %); normal drift in its direction +0.10 %, total +0.22 %; 587 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.826 (below 1), 278 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/047-03.e1_sharp-fall-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/047-03.e1_sharp-fall-next-day-rebound_1d`
Measure: `measure.py`
