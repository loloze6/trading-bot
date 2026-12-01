---
plan: 074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d
idea: 074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (431 of 431; 90 % needed).
Evidence:
- Main measure: mean next-day unusual move on the cases, short direction: 0.0148785; t of the mean, cases pooled by day: 2.22453 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; on at least 30 case-days)
- Supporting check: mean unusual move, larger-size half minus smaller-size half: None, passed: False
- Counts: case-days: 169, cases: 416
- Decided by: t >= 2 but the supporting check (larger-size half minus smaller-size half above 0) fails.
- Reading: Wide is the bar's range over the mean range of the last 20 bars including the current one (exclude_current = 0), fall5 is the recorded prior_fall raw value (recomputed from closes where absent) and active bars whose situation cannot be computed from the window's own bars are left out of the agreement; a case is a forecast move of at least 2 points further short from its lowest short level since the last bet, the t clusters cases by UTC day, and the supporting check splits cases into size strictly above the median versus at or below it.
- Size: unusual move +1.49 % (t 2.23, the cases of one day together: 169 days) per case over 1 bars, 0.288 of the coin's usual move (5.28 %); normal drift in its direction -0.14 %, total +1.35 %; 416 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.225 (not below 1), 169 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night9_chopdeep_run/plans/074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d.md`
Record: `steps_cards/04_backtest/replay_night9_chopdeep_run/backtests/074-01.b1.b1.b1.b1.g1_falling-drop-bounce-fade_1d`
Measure: `measure.py`
