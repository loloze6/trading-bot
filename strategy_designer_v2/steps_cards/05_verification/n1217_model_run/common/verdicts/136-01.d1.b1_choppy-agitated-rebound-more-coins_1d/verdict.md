---
plan: 136-01.d1.b1_choppy-agitated-rebound-more-coins_1d
idea: 136-01.d1.b1_choppy-agitated-rebound-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1570 of 1570; 90 % needed).
Evidence:
- Main measure: OLS slope of next-2-bar excess return on forecast, choppy agitated grid bars, pooled: 0.000818775; OLS slope t: 2.61758 (threshold: slope t >= 2 with the check passing confirms; slope t <= -2 rejects)
- Supporting check: mean next-2-bar excess return on regime grid bars with forecast > 0, above 0: 0.00332228, passed: True
- Counts: independent grid cases with forecast above 0 in the regime: 760, choppy agitated grid bars: 1541
- Decided by: The slope's t is 2.62 (2 or more) and the mean excess return after scaled falls is above 0: the confirm rule.
- Reading: The slope is an OLS fit with intercept of the excess 2-bar return on the forecast over every choppy agitated grid bar (forecast 0 included), the coin's mean 2-bar return taken over all its windows' grid bars in every regime, and the plan's 'fewer than 100 cases' is applied as the minimum count (not observable).
- Size: unusual move +0.79 % (t 2.30, the cases of one day together: 534 days) per case over 2 bars, 0.115 of the coin's usual move (7.29 %); normal drift in its direction +0.23 %, total +1.03 %; 940 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/n1217_model_run/plans/136-01.d1.b1_choppy-agitated-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/n1217_model_run/common/backtests/136-01.d1.b1_choppy-agitated-rebound-more-coins_1d`
Measure: `measure.py`
