---
plan: 040-01_agitated-fall-size-next-day-rebound_1d
idea: 040-01_agitated-fall-size-next-day-rebound
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: OLS slope of next-day excess return on forecast (forecast > 0 bars): 0.000389533; OLS slope t: 4.16285 (threshold: confirm: slope > 0 with t >= 2 (and timing gain > 0); reject: slope < 0 with t <= -2)
- Supporting check: book timing gain before costs (mean daily): 0.000346873, passed: True
- Counts: bars with forecast > 0: 8853
- Decided by: The slope is positive with t >= 2 and the timing gain is above 0 (confirm rule).
- Reading: Agitated profile read as regime 'unknown' (the volatility-percentile veto sends the rest to 'chop'), the day's fall as a negative recorded raw value (price return where not recorded); the timing gain is computed before costs as position after the bar's trade x next-bar return minus position x the coin's all-window mean daily return, averaged over coins per day then over days; the slope's t is the OLS t.
- Size: unusual move +0.14 % (t 0.79, the cases of one day together: 1577 days) per case over 1 bars, 0.028 of the coin's usual move (4.79 %); normal drift in its direction +0.11 %, total +0.25 %; 5844 cases
- Direction check on folds A, D (the years step 7 does not explore): not judged: no check fold (the plan has none, or the backtest did not run on its folds)
Plan: `steps_cards/03_test_plan/night7_steadydecline_run/plans/040-01_agitated-fall-size-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/night7_steadydecline_run/common/backtests/040-01_agitated-fall-size-next-day-rebound_1d`
Measure: `measure.py`
