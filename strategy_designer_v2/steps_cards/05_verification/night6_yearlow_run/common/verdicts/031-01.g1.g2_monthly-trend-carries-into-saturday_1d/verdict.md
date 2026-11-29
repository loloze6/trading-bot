---
plan: 031-01.g1.g2_monthly-trend-carries-into-saturday_1d
idea: 031-01.g1.g2_monthly-trend-carries-into-saturday
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: t of the daily-summed forecast/10 x excess next-bar return on Friday-close trending cases: 0.059448; t of the mean across days: 2.44293 (threshold: t of 2 or more confirms (with top-minus-bottom above 0); t of -2 or less rejects; at least 200 distinct Friday days)
- Supporting check: Saturday excess return, top third minus bottom third of forecast (Welch t 5.490): 0.00734367, passed: True
- Counts: distinct Friday days with cases: 554, coin-cases: 7906, cases per third: 2635
- Decided by: The main measure's t is 2 or more and the top-minus-bottom difference is above 0.
- Reading: Cases are all Friday-start bars with regime 'trending' and a next bar in the same window (forecast 0 included), the coin's mean is its mean next-bar return over all windows, the thirds are the lowest and highest floor(n/3) cases pooled across coins by forecast (stable sort), and only the 200-day minimum is applied as a hard count since the 2,000 coin-cases is stated as 'about'.
- Size: unusual move +0.25 % (t 1.89, the cases of one day together: 553 days) per case over 1 bars, 0.047 of the coin's usual move (5.44 %); normal drift in its direction -0.00 %, total +0.25 %; 6825 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night6_yearlow_run/plans/031-01.g1.g2_monthly-trend-carries-into-saturday_1d.md`
Record: `steps_cards/04_backtest/night6_yearlow_run/common/backtests/031-01.g1.g2_monthly-trend-carries-into-saturday_1d`
Measure: `measure.py`
