---
plan: 134-01.g1.b1.b2_falling-calm-failed-rebound-slide_1d
idea: 134-01.g1.b1.b2_falling-calm-failed-rebound-slide
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (112 of 112; 90 % needed).
Evidence:
- Main measure: mean short-signed unusual 20-bar move (return minus coin drift) per case: 0.063421; t of the mean, cases grouped by day: 1.99964 (threshold: confirm: mean > 0 with day-grouped t >= 2 and Spearman > 0; reject: mean < 0 with t <= -2)
- Supporting check: Spearman(|forecast|, short-signed unusual move) > 0: 0.104106, passed: True
- Counts: cases: 73, distinct days: 43
- Decided by: Inconclusive: the t of the mean short-signed unusual move lies between -2 and 2 (or cannot be computed).
- Reading: The detector's unrecorded fall2 is rebuilt per window from closes as the 1-bar return two bars earlier over the standard deviation (ddof 1) of the 20 one-bar returns ending on that bar, falling back to the detector's 'trending' slot only on early window bars where it cannot be rebuilt; a case is a short-side bet (a rise of |forecast| on the short side of at least 2 points from its lowest level since the last bet, reset at flat), kept once per 20-bar grid cell of each window (the first one); the drift is the coin's mean 20-bar return on the non-overlapping grid of all its windows; t groups cases by UTC day (clustered standard error with a G/(G-1) correction); fewer than 30 cases or 20 days gives 'not observable'.
- Size: unusual move +6.34 % (t 2.02, the cases of one day together: 43 days) per case over 20 bars, 0.268 of the coin's usual move (23.80 %); normal drift in its direction -1.52 %, total +4.82 %; 73 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.000 (not below 1), 73 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.b2_falling-calm-failed-rebound-slide_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.b2_falling-calm-failed-rebound-slide_1d`
Measure: `measure.py`
