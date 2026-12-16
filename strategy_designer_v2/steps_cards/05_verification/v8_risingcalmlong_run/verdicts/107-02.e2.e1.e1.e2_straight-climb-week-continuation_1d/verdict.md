---
plan: 107-02.e2.e1.e1.e2_straight-climb-week-continuation_1d
idea: 107-02.e2.e1.e1.e2_straight-climb-week-continuation
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1827 of 1827; 90 % needed).
Evidence:
- Main measure: slope of next-5-bar excess return (vs holding) on forecast, grid bars with forecast > 0: 0.000639282; slope t (day-clustered OLS): 0.636329 (threshold: confirm: t >= 2 with top-minus-bottom fifth > 0 and >= 100 grid cases; reject: t <= -2 with >= 100 grid cases)
- Supporting check: top-minus-bottom fifth mean excess 5-bar return: 0.0145347, passed: True
- Counts: grid cases: 345
- Decided by: Slope t = 0.64 lies between -2 and 2, with 345 grid cases. No effect (common/verdicts.md): t in the idea's direction +0.636 (below 1), 345 cases (30 needed).
- Reading: Situation checked from the in-window 10-day close return (first 10 rows of a window left out); holding = coin's mean non-overlapping 5-bar return over all its windows; slope t uses OLS with standard errors clustered by UTC day (CR1) to pool same-day cases; top and bottom fifths are the round(n/5) highest and lowest forecasts after a stable sort.
- Size: unusual move +0.70 % (t 0.83, the cases of one day together: 232 days) per case over 5 bars, 0.050 of the coin's usual move (11.88 %); normal drift in its direction +0.95 %, total +1.65 %; 317 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.636 (below 1), 345 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmlong_run/plans/107-02.e2.e1.e1.e2_straight-climb-week-continuation_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmlong_run/backtests/107-02.e2.e1.e1.e2_straight-climb-week-continuation_1d`
Measure: `measure.py`
