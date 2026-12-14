---
plan: 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback_1d
idea: 039-02.d3.b1.b1_wide-day-high-close-next-day-giveback
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (884 of 884; 90 % needed).
Evidence:
- Main measure: t of mean of (-forecast/10) x (coin mean daily return - next-day return), cases summed per day: 0.0047537; t of the mean (daily sums): 1.23106 (threshold: t >= 2 confirms (with the check passing); t <= -2 rejects)
- Supporting check: mean excess next-day return, larger |forecast| half minus smaller half: -0.00604532, passed: True
- Counts: bars with a forecast below 0: 884, cases with a next-day return: 881, days: 606
- Decided by: The main measure's t is between -2 and 2.
- Reading: Situation = raw close-minus-mid-range in percent of close > 0 with forecast < 0; the 100-bar minimum counts every forecast-below-0 bar across coins and windows (the measures use those with a next bar in the same window); cases are grouped by UTC day of the bar's timestamp; the larger half is |forecast| above the median, the smaller half at or below it.
- Size: unusual move +0.40 % (t 1.51, the cases of one day together: 410 days) per case over 1 bars, 0.076 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total +0.25 %; 574 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.231 (not below 1), 881 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/039-02.d3.b1.b1_wide-day-high-close-next-day-giveback_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/039-02.d3.b1.b1_wide-day-high-close-next-day-giveback_1d`
Measure: `measure.py`
