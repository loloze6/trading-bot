---
plan: 022-01_learned-combined-signal-score.b1_rebound-after-large-daily-falls_1d
idea: 022-01_learned-combined-signal-score.b1_rebound-after-large-daily-falls
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: pooled OLS slope of next-day excess return on forecast: 0.00021451; OLS slope t: 6.18349 (threshold: slope t >= 2 confirms (with supporting check); t <= -2 rejects; otherwise inconclusive)
- Supporting check: mean next-day excess return on bars with forecast > 0: 0.000760856, passed: True
- Counts: bars with forecast > 0: 27710, bars: 55178
- Decided by: The slope's t is 2 or more and the mean next-day excess return on forecast > 0 bars is above 0.
- Reading: The 300-bar minimum is counted on forecast > 0 bars that have a next-day return inside their window, and a shortfall is reported as 'not observable' per the workflow; the slope's t is the ordinary OLS t over every pooled bar, with the coin mean taken over all its windows' 1-bar returns.
- Size: unusual move +0.09 % (t 0.66, the cases of one day together: 2418 days) per case over 1 bars, 0.015 of the coin's usual move (5.44 %); normal drift in its direction +0.13 %, total +0.22 %; 14990 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night3_learned_run/plans/022-01_learned-combined-signal-score.b1_rebound-after-large-daily-falls_1d.md`
Record: `steps_cards/04_backtest/night3_learned_run/common/backtests/022-01_learned-combined-signal-score.b1_rebound-after-large-daily-falls_1d`
Measure: `measure.py`
