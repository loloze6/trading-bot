---
plan: 058-02.b1.b2.b1.b2_calm-market-range-position_1d
idea: 058-02.b1.b2.b1.b2_calm-market-range-position
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (17373 of 17373; 90 % needed).
Evidence:
- Main measure: clustered-by-day t of the slope of 5-bar excess return on the recorded forecast: 0.000231464; OLS slope t, day-clustered: 0.710052 (threshold: slope t >= +2 (with timing part > 0) confirms; slope t <= -2 rejects)
- Supporting check: book's mean daily return before costs minus its gain from the market's rise (timing part): 0.00153875, passed: True
- Counts: non-overlapping in-profile cases: 3375, distinct days: 507
- Decided by: The slope's t lies between -2 and +2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.710 (below 1), 3375 cases (30 needed).
- Reading: Expected side taken as the sign of the close's range position (long above the 20-day midpoint, short below), from last_history_value or recomputed from prices; in-profile means regime_agitation == 'calm'; all in-profile grid bars enter the regression, forecast 0 included; the coin's mean 5-bar return is over the non-overlapping grid of all its windows; the slope's t uses day-clustered standard errors; the timing part uses calm coin-days only; the plan's minimum counts not reached gives 'not observable' as the workflow requires.
- Size: unusual move +0.39 % (t 1.18, the cases of one day together: 1167 days) per case over 5 bars, 0.034 of the coin's usual move (11.28 %); normal drift in its direction +0.01 %, total +0.40 %; 3153 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.710 (below 1), 3375 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/058-02.b1.b2.b1.b2_calm-market-range-position_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/058-02.b1.b2.b1.b2_calm-market-range-position_1d`
Measure: `measure.py`
