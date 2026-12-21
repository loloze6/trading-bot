---
plan: 134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins_1d
idea: 134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (159 of 159; 90 % needed).
Evidence:
- Main measure: mean signed excess 20-bar return after short bets: 0.0528045; t of the mean, cases of one day pooled: 1.94142 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; at least 30 cases)
- Supporting check: larger-short half minus smaller-short half mean signed excess return: 0.0614652, passed: True
- Counts: cases: 101, days: 54
- Decided by: The t lies between -2 and 2 (or its sign disagrees with the mean's), meeting neither rule.
- Reading: Situation computed per window as the simple close-to-close return two bars back over the std (ddof 1) of the 20 one-day returns ending that day, at or below -2, active bars whose value cannot be computed from the window's bars being left out of the check; a case is a short bet (forecast falling below 0 by at least 2 points from its least-short level since the last bet, reset at flat or side change), kept once per 20-bar grid cell of its window (the first one) and only when its 20-bar return lies inside the window; the drift is the coin's mean non-overlapping 20-bar return over all its windows; t is the day-clustered t (deviations summed per day, G/(G-1) correction); the smaller-short half is the cases with |forecast| at or below the median; the plan's 'fewer than 30 cases' is treated as the minimum count (not observable).
- Size: unusual move +5.28 % (t 1.96, the cases of one day together: 54 days) per case over 20 bars, 0.225 of the coin's usual move (23.80 %); normal drift in its direction -1.14 %, total +4.14 %; 101 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.941 (not below 1), 101 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.b2.b1_failed-rebound-slide-more-coins_1d`
Measure: `measure.py`
