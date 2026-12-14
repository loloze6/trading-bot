---
plan: 039-02.d3.b1_choppy-high-close-giveback-more-coins_1d
idea: 039-02.d3.b1_choppy-high-close-giveback-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1724 of 1724; 90 % needed).
Evidence:
- Main measure: slope of next-day excess return on post_pipeline_value, regime bars pooled: 0.000240365; day-clustered t: 1.71243 (threshold: confirm: slope > 0 with t >= 2 and timing gain > 0; reject: slope < 0 with t <= -2)
- Supporting check: book timing gain before costs on regime days: 0.0005861, passed: True
- Counts: regime bars: 1715, distinct days: 1038
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Situation check compares the forecast's sign on active bars with minus the sign of the raw close location (regime left to its own columns); the slope uses post_pipeline_value where recorded and rebuilds it from prices (standardise 60/20, negate) within the window where not; regime bars are regime_trend 'choppy' and regime_agitation 'agitated'; the clustered t uses the sandwich variance with each UTC day's scores summed and a G/(G-1) correction; the timing gain uses postRebalance_current_allocation x next-day return minus allocation x coin mean, averaged over coins in the regime per day then over days; the plan's 300-bar/100-day floor is treated as the minimum count.
- Size: unusual move +0.38 % (t 2.09, the cases of one day together: 801 days) per case over 1 bars, 0.074 of the coin's usual move (5.20 %); normal drift in its direction -0.00 %, total +0.38 %; 1188 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.712 (not below 1), 1038 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/039-02.d3.b1_choppy-high-close-giveback-more-coins_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/039-02.d3.b1_choppy-high-close-giveback-more-coins_1d`
Measure: `measure.py`
