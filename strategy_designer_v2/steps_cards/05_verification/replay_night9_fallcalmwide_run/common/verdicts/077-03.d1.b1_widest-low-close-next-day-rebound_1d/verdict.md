---
plan: 077-03.d1.b1_widest-low-close-next-day-rebound_1d
idea: 077-03.d1.b1_widest-low-close-next-day-rebound
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (136 of 136; 90 % needed).
Evidence:
- Main measure: mean excess next-day return (vs coin's all-window mean), on long bars: 0.015303; t of the mean, cases of one day summed: 1.4877 (threshold: confirm: mean > 0 with t >= 2 and upper-minus-lower > 0; reject: mean < 0 with t <= -2; fewer than 30 days: inconclusive)
- Supporting check: upper-half minus lower-half (median forecast) mean excess return, Welch: None, passed: None
- Counts: cases: 133, independent days: 91
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Situation checked with the Fidelity's lower-quarter close (CloseLocationInRange 'high' = (high-close)/(high-low) >= 0.75) and range/close over the std (ddof 1, at least 20 of the last 30 in-window returns) >= 2 with a 5% tolerance, on active bars where it can be recomputed; 'position above 0' read as postRebalance_current_allocation > 0; the t clusters cases by UTC day (deviations summed per day); the median split puts forecasts above the median in the upper half, the rest in the lower.
- Size: unusual move +1.33 % (t 1.26, the cases of one day together: 89 days) per case over 1 bars, 0.290 of the coin's usual move (4.82 %); normal drift in its direction +0.14 %, total +1.47 %; 126 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.488 (not below 1), 133 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_fallcalmwide_run/plans/077-03.d1.b1_widest-low-close-next-day-rebound_1d.md`
Record: `steps_cards/04_backtest/replay_night9_fallcalmwide_run/common/backtests/077-03.d1.b1_widest-low-close-next-day-rebound_1d`
Measure: `measure.py`
