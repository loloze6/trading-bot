---
plan: 058-02.b1.b2.b1.b2_calm-market-range-position_1d
idea: 058-02.b1.b2.b1.b2_calm-market-range-position
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (14604 of 14604; 90 % needed).
Evidence:
- Main measure: clustered-by-day t of the slope of 5-bar excess return on the recorded forecast: 0.000420664; OLS slope t, day-clustered: 1.32761 (threshold: slope t >= +2 (with timing part > 0) confirms; slope t <= -2 rejects)
- Supporting check: book's mean daily return before costs minus its gain from the market's rise (timing part): 0.00159262, passed: True
- Counts: non-overlapping in-profile cases: 2853, distinct days: 465
- Decided by: The slope's t lies between -2 and +2 (inconclusive rule).
- Reading: Expected side taken as the sign of the close's range position (long above the 20-day midpoint, short below), from last_history_value or recomputed from prices; in-profile means regime_agitation == 'calm'; all in-profile grid bars enter the regression, forecast 0 included; the coin's mean 5-bar return is over the non-overlapping grid of all its windows; the slope's t uses day-clustered standard errors; the timing part uses calm coin-days only; the plan's minimum counts not reached gives 'not observable' as the workflow requires.
- Size: unusual move +0.71 % (t 2.22, the cases of one day together: 1077 days) per case over 5 bars, 0.060 of the coin's usual move (11.38 %); normal drift in its direction -0.01 %, total +0.70 %; 2670 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.328 (not below 1), 2853 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2_calm-market-range-position_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/backtests/058-02.b1.b2.b1.b2_calm-market-range-position_1d`
Measure: `measure.py`
