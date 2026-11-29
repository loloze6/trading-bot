---
plan: 058-01.g2.g1.g1.d1.d2_first-up-day-fade-concave_1d
idea: 058-01.g2.g1.g1.d1.d2_first-up-day-fade-concave
fit: adapted
status: confirmed
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual next-day fall on case bars, summed per day: 0.0197876; t of the mean across days: 2.62587 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2; at least 100 case-days)
- Supporting check: mean unusual fall, |forecast| above median minus below median: 0.00343913, passed: True
- Counts: case-days: 570, cases: 1813, active bars: 1779
- Decided by: Mean unusual fall above 0 with t >= 2 and the high-|forecast| minus low-|forecast| difference above 0.
- Reading: The falling-agitated profile is taken from the recorded regime (its detector components are not recorded and their 365-bar lookback cannot be rebuilt inside a window) while the streak of exactly 1 is recomputed from closes (first two bars of each window left out); the supporting check splits individual cases strictly above and below the cases' median |forecast|, cases equal to it left out.
- Size: unusual move +0.62 % (t 2.61, the cases of one day together: 567 days) per case over 1 bars, 0.128 of the coin's usual move (4.79 %); normal drift in its direction -0.09 %, total +0.53 %; 1797 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night8_fallingagitated_run/plans/058-01.g2.g1.g1.d1.d2_first-up-day-fade-concave_1d.md`
Record: `steps_cards/04_backtest/night8_fallingagitated_run/common/backtests/058-01.g2.g1.g1.d1.d2_first-up-day-fade-concave_1d`
Measure: `measure.py`
