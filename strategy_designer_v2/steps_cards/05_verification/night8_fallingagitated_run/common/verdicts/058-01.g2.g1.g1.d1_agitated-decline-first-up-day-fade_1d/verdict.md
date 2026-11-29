---
plan: 058-01.g2.g1.g1.d1_agitated-decline-first-up-day-fade_1d
idea: 058-01.g2.g1.g1.d1_agitated-decline-first-up-day-fade
fit: exact
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean next-day short-signed return beyond the coin's mean daily return: 0.00622115; t of the mean, cases of one day taken together: 2.6505 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: top-half minus bottom-half |forecast| short-signed excess return: 0.00336038, passed: True
- Counts: cases: 1813, days: 570
- Decided by: the main mean is positive with t >= 2 and the top-minus-bottom difference is positive (confirm rule)
- Reading: situation recomputed from closes within each window as close[t]>close[t-1] and close[t-1]<=close[t-2] with a short forecast; active bars on a window's first two rows (streak not computable) are left out; the falling-agitated profile (365-day volatility percentile) cannot be rebuilt from the record's windows and is not re-checked; the t clusters cases by UTC day (deviations from the mean summed per day, with a D/(D-1) correction); the top and bottom halves split the cases sorted by |forecast| (ties ordered by time then coin), the bottom half taking the extra case when the count is odd; fewer than 100 cases is reported as not observable
- Size: unusual move +0.62 % (t 2.61, the cases of one day together: 567 days) per case over 1 bars, 0.128 of the coin's usual move (4.79 %); normal drift in its direction -0.09 %, total +0.53 %; 1797 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night8_fallingagitated_run/plans/058-01.g2.g1.g1.d1_agitated-decline-first-up-day-fade_1d.md`
Record: `steps_cards/04_backtest/night8_fallingagitated_run/common/backtests/058-01.g2.g1.g1.d1_agitated-decline-first-up-day-fade_1d`
Measure: `measure.py`
