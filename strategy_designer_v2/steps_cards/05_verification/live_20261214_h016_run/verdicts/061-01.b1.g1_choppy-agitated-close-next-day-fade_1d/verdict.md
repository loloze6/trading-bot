---
plan: 061-01.b1.g1_choppy-agitated-close-next-day-fade_1d
idea: 061-01.b1.g1_choppy-agitated-close-next-day-fade
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (884 of 884; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on forecast (regime short bars): 0.000706445; t (day-clustered SE): 2.02527 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2; else inconclusive)
- Supporting check: mean next-day excess return of top third |forecast| short bars: -0.00547155, passed: True
- Counts: distinct days with a short case: 606, short cases: 881
- Decided by: The slope is positive with t >= 2 and the top-third |forecast| short bars have a negative mean excess return.
- Reading: Situation check: active bars (forecast != 0) must have close_loc raw value > 0 (close above mid-range) and forecast < 0; main measure: OLS slope with intercept of next-day excess return on forecast over regime (choppy+agitated) bars with forecast < 0, t from day-clustered (UTC day) sandwich standard errors with G/(G-1) correction; supporting check: the floor(n/3) (at least 1) regime short bars with largest |forecast|; the plan's 'fewer than 100 distinct days' minimum is applied as 'not observable'.
- Size: unusual move +0.44 % (t 1.72, the cases of one day together: 427 days) per case over 1 bars, 0.085 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total +0.29 %; 601 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0004634 on the check half (2022 onward) against +0.0007064 on every window
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/061-01.b1.g1_choppy-agitated-close-next-day-fade_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/061-01.b1.g1_choppy-agitated-close-next-day-fade_1d`
Measure: `measure.py`
