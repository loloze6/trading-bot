---
plan: 098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade_1d
idea: 098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2429 of 2429; 90 % needed).
Evidence:
- Main measure: mean excess 2-bar fall after short forecasts (vs coin's mean 2-bar return): 0.00622671; day-clustered t: 2.54984 (threshold: confirm t >= 2 (with thinner-minus-thicker > 0); reject t <= -2; otherwise inconclusive)
- Supporting check: mean excess fall, thinner half minus thicker half (split at median |forecast|): 0.00452768, passed: True
- Counts: cases: 1171, distinct days: 559
- Decided by: Mean excess fall has t >= 2 and the thinner-minus-thicker difference is positive.
- Reading: Cases are all grid bars (positions 0,2,4,... of each window) with forecast < 0, not further filtered by regime; the day-clustered SE is sqrt(G/(G-1) * sum over days of (summed deviations)^2) / n; the thinner half is |forecast| strictly above the median, the thicker half at or below it; the plan's 'fewer than 30 cases or 30 days' rule is treated as the minimum count (not observable).
- Size: unusual move +0.48 % (t 2.05, the cases of one day together: 667 days) per case over 2 bars, 0.079 of the coin's usual move (7.25 %); normal drift in its direction -0.33 %, total +0.14 %; 1097 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.005639 on the check half (2022 onward) against +0.006227 on every window
Plan: `steps_cards/03_test_plan/night20261210_c3_run/plans/098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c3_run/backtests/098-02.g1.g1.g1.b1.g2_calm-uptrend-thin-volume-fade_1d`
Measure: `measure.py`
