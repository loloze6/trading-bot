---
plan: 066-02_falling-agitated-year-scaled-fall-rebound_1d
idea: 066-02_falling-agitated-year-scaled-fall-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2109 of 2109; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on forecast, over bars with forecast > 0: 0.000196891; slope t, cases of one day pooled (clustered by day): 0.873657 (threshold: confirm if slope t >= 2 with mean excess > 0; reject if slope t <= -2; otherwise inconclusive)
- Supporting check: mean next-day excess return over bars with forecast > 0 is above 0: 0.0020997, passed: True
- Counts: bars with forecast > 0: 2080, distinct days: 727
- Decided by: The slope's t is between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.874 (below 1), 727 cases (30 needed).
- Reading: The situation is any one-day fall (raw value < 0), because 'large' is graded, and the side is long. The sample is every bar with forecast > 0 that has a next close in the same window (horizon 1, so every bar is on the grid). The coin's mean is the mean of all its in-window next-day returns. The slope comes from OLS with an intercept, and its t uses a standard error clustered by UTC calendar day, with the G/(G-1) correction.
- Size: unusual move +0.28 % (t 1.02, the cases of one day together: 437 days) per case over 1 bars, 0.062 of the coin's usual move (4.82 %); normal drift in its direction +0.08 %, total +0.36 %; 1083 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.874 (below 1), 727 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppycalm_run/plans/066-02_falling-agitated-year-scaled-fall-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppycalm_run/common/backtests/066-02_falling-agitated-year-scaled-fall-rebound_1d`
Measure: `measure.py`
