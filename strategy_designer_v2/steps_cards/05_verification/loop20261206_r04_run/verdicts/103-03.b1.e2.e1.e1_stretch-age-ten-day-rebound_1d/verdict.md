---
plan: 103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d
idea: 103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1709 of 1709; 90 % needed).
Evidence:
- Main measure: Welch t of old-stretch (age>=21) minus young-stretch (age<=10) mean 10-bar return above drift: 0.0494761; Welch t: 2.13892 (threshold: confirm if t >= 2 with old mean above drift; reject if t <= -2; at least 30 old and 30 young cases)
- Supporting check: old cases' mean 10-bar return minus drift above 0: 0.0342156, passed: True
- Counts: old cases: 88, young cases: 37
- Decided by: Welch t of old minus young is 2.14 (>= 2) and the old cases' mean is above drift.
- Reading: Cases are grid bars (0, 10, 20, ... of each window, with the bar 10 ahead in the same window) where regime_trend is 'falling' and regime_agitation is 'agitated' and the age is recorded; young means a raw age of 10 or less as written; drift is the coin's mean 10-bar return on the same grid over all its windows; the plan's 30-case minimum, when unmet, gives 'not observable'.
- Size: unusual move +0.49 % (t 0.25, the cases of one day together: 58 days) per case over 10 bars, 0.025 of the coin's usual move (15.21 %); normal drift in its direction +1.15 %, total +1.64 %; 75 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): not judged: too few cases on the check half (2022 onward) (28 cases, None days)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d`
Measure: `measure.py`
