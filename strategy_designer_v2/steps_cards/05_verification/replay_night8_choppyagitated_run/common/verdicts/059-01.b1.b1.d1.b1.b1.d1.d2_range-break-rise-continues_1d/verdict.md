---
plan: 059-01.b1.b1.d1.b1.b1.d1.d2_range-break-rise-continues_1d
idea: 059-01.b1.b1.d1.b1.b1.d1.d2_range-break-rise-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2253 of 2253; 90 % needed).
Evidence:
- Main measure: forecast-weighted mean excess 14-bar return on grid bars with forecast > 0: 0.0361779; t of the weighted mean, cases pooled by day: 0.790471 (threshold: confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of excess 14-bar return on forecast > 0: 0.00436565, passed: True
- Counts: grid bars with forecast > 0: 157, distinct days: 69
- Decided by: Inconclusive rule: the t of the forecast-weighted mean excess return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.790 (below 1), 69 cases (30 needed).
- Reading: The situation is a bar whose raw component value (7-day return over the 30-day mean absolute 7-day return, times the always-positive proximity weight 1/(1+D)) is above 0, so 'near the high' is the continuous weight rather than a cut-off, falling back to a positive 7-day return from closes when the raw value is not recorded, and the side is long; the criterion sample is the grid bars with forecast > 0 and a 14-bar return inside the window (no extra regime filter, as the plan states none), the drift is the coin's mean non-overlapping 14-bar grid return over all its windows, and the t pools cases by UTC day (per-day sums of weighted deviations, with a G/(G-1) correction).
- Size: unusual move +2.06 % (t 1.29, the cases of one day together: 202 days) per case over 14 bars, 0.090 of the coin's usual move (17.89 %); normal drift in its direction +1.63 %, total +3.69 %; 277 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.790 (below 1), 69 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_choppyagitated_run/plans/059-01.b1.b1.d1.b1.b1.d1.d2_range-break-rise-continues_1d.md`
Record: `steps_cards/04_backtest/replay_night8_choppyagitated_run/common/backtests/059-01.b1.b1.d1.b1.b1.d1.d2_range-break-rise-continues_1d`
Measure: `measure.py`
