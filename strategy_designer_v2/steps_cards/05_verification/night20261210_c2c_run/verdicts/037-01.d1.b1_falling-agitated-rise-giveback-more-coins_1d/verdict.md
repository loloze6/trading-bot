---
plan: 037-01.d1.b1_falling-agitated-rise-giveback-more-coins_1d
idea: 037-01.d1.b1_falling-agitated-rise-giveback-more-coins
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (962 of 962; 90 % needed).
Evidence:
- Main measure: mean next-day unusual move of short-forecast bars, short direction (drift removed): -0.000575915; t of the mean, cases of one day summed into one: -0.260147 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; at least 100 cases on at least 60 days)
- Supporting check: OLS slope of next-day unusual move (short direction) on |forecast|: 0.000342856, passed: True
- Counts: cases: 958, days with a case: 472
- Decided by: The t lies between -2 and 2 (or cannot be computed): inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.260 (below 1), 472 cases (30 needed).
- Reading: A case is every bar with forecast < 0 that has a next close in its window (the plan's 'bar with a short forecast' on the 1-bar grid, with no extra regime filter since the forecast is already regime-gated); the drift is the coin's mean 1-bar return over all its windows; t uses a day-clustered standard error (deviations summed per UTC day, with G/(G-1) correction); the slope is positive when strictly > 0.
- Size: unusual move -0.12 % (t -0.47, the cases of one day together: 362 days) per case over 1 bars, -0.025 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.23 %; 629 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.260 (below 1), 472 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/037-01.d1.b1_falling-agitated-rise-giveback-more-coins_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/037-01.d1.b1_falling-agitated-rise-giveback-more-coins_1d`
Measure: `measure.py`
