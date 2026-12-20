---
plan: 136-01.d1.b1_choppy-agitated-rebound-more-coins_1d
idea: 136-01.d1.b1_choppy-agitated-rebound-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (943 of 943; 90 % needed).
Evidence:
- Main measure: OLS slope of next-2-bar excess return on forecast, choppy agitated grid bars, pooled: 0.000876886; OLS slope t: 2.043 (threshold: slope t >= 2 with the check passing confirms; slope t <= -2 rejects)
- Supporting check: mean next-2-bar excess return on regime grid bars with forecast > 0, above 0: 0.00464329, passed: True
- Counts: independent grid cases with forecast above 0 in the regime: 473, choppy agitated grid bars: 929
- Decided by: The slope's t is 2.04 (2 or more) and the mean excess return after scaled falls is above 0: the confirm rule.
- Reading: The slope is an OLS fit with intercept of the excess 2-bar return on the forecast over every choppy agitated grid bar (forecast 0 included), the coin's mean 2-bar return taken over all its windows' grid bars in every regime, and the plan's 'fewer than 100 cases' is applied as the minimum count (not observable).
- Size: unusual move +0.80 % (t 1.92, the cases of one day together: 395 days) per case over 2 bars, 0.109 of the coin's usual move (7.36 %); normal drift in its direction +0.30 %, total +1.10 %; 563 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0005279 on the check half (2022 onward) against +0.0008769 on every window
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.d1.b1_choppy-agitated-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/backtests/136-01.d1.b1_choppy-agitated-rebound-more-coins_1d`
Measure: `measure.py`
