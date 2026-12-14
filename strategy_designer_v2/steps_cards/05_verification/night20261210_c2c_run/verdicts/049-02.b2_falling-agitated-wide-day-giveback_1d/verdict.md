---
plan: 049-02.b2_falling-agitated-wide-day-giveback_1d
idea: 049-02.b2_falling-agitated-wide-day-giveback
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2544 of 2544; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on abs(forecast), pooled: 9.04328e-06; slope t, same-day cases summed (clustered by day): 0.0353812 (threshold: confirm if slope t <= -2 (and supporting mean > 0); reject if slope t >= +2; else inconclusive)
- Supporting check: mean next-day excess return, short direction: -0.00129349, passed: False
- Counts: bars in the regime with a nonzero forecast: 2523, distinct days: 859
- Decided by: The slope's t lies between -2 and +2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.035 (below 1), 859 cases (30 needed).
- Reading: Situation for the check is a positive raw value (close above the day's low, graded by the prior 30-day mean range; recomputed from prices where not recorded) with a negative forecast; the coin's mean daily return is over all bars of all its windows; bars without a next close in their window are left out and the minimum counts are taken on the bars used; the day-clustered t uses a cluster-robust (sandwich) standard error with the G/(G-1) correction; returns never cross windows but the regression pools all windows; days are UTC calendar dates of the bar's timestamp.
- Size: unusual move -0.06 % (t -0.28, the cases of one day together: 493 days) per case over 1 bars, -0.010 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.17 %; 1037 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.035 (below 1), 859 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/049-02.b2_falling-agitated-wide-day-giveback_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/049-02.b2_falling-agitated-wide-day-giveback_1d`
Measure: `measure.py`
