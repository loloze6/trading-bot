---
plan: 042-01_falling-agitated-low-close-rebound_1d
idea: 042-01_falling-agitated-low-close-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day excess return on low_close raw value (in-profile): 0.00760455; slope t (day-clustered): 1.44222 (threshold: slope t >= +2 with bottom-fifth mean > 0 confirms; slope t <= -2 rejects)
- Supporting check: mean next-day excess return, in-profile bars with raw >= 0.8: 0.00198298, passed: True
- Counts: in-profile bars: 6944, bottom-fifth bars: 1439, days (in-profile): 1452, active bars: 6932
- Decided by: The slope's t is between -2 and +2.
- Reading: The falling agitated profile is read as the bars whose recorded regime is 'unknown' (the only regime with a strategy, the vetoes sending every other bar to 'chop'), the situation as an in-profile bar whose close sits below the day's high (raw value > 0) on the long side, the coin's mean daily return over all its windows' bars, every bar as a 1-bar case, and the slope's t as an OLS slope with day-clustered (per-day summed) standard error.
- Size: unusual move +0.22 % (t 0.95, the cases of one day together: 915 days) per case over 1 bars, 0.048 of the coin's usual move (4.79 %); normal drift in its direction +0.09 %, total +0.31 %; 3062 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.442 (not below 1), 1439 cases (30 needed)
Plan: `steps_cards/03_test_plan/night7_chopreversal_run/plans/042-01_falling-agitated-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/night7_chopreversal_run/common/backtests/042-01_falling-agitated-low-close-rebound_1d`
Measure: `measure.py`
