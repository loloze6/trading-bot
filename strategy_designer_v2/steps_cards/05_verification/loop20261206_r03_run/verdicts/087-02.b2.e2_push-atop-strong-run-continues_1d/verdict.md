---
plan: 087-02.b2.e2_push-atop-strong-run-continues_1d
idea: 087-02.b2.e2_push-atop-strong-run-continues
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (80 of 80; 90 % needed).
Evidence:
- Main measure: mean 10-day excess return of bets over coin's normal 10-day drift: 0.0318607; t of mean, cases of one day taken together: 0.950995 (threshold: confirm: mean > 0 with t >= 2 (and slope > 0); reject: mean < 0 with t <= -2, or main confirms with slope t <= -2)
- Supporting check: OLS slope of 10-day excess return on raw run20_scaled: -0.0437972, passed: False
- Counts: cases: 36, distinct days: 34
- Decided by: Inconclusive: the main t is between -2 and 2 (neither the confirm nor the reject rule holds). No effect (common/verdicts.md): t in the idea's direction +0.951 (below 1), 36 cases (30 needed).
- Reading: Situation recomputed as push3>=2 and run20>=2 (30-day std of daily returns incl. the bar, ddof 1, times sqrt(period)), run20 taken from the recorded run20_scaled when present, active bars whose push3 cannot be computed inside the window (first ~33 rows) left out of the agreement (17 such bars); cases are the first long bet per 10-bar grid cell with its 10-bar return inside the window, the minimum counts (30 cases, 20 days) give 'not observable' when missed, the day-clustered t uses a G/(G-1) correction, the slope and its t are ordinary least squares on cases with a recorded run20_scaled, and no regime filter is added to the cases.
- Size: unusual move +3.19 % (t 0.97, the cases of one day together: 34 days) per case over 10 bars, 0.256 of the coin's usual move (16.71 %); normal drift in its direction +1.59 %, total +4.78 %; 36 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.951 (below 1), 36 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r03_run/plans/087-02.b2.e2_push-atop-strong-run-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r03_run/backtests/087-02.b2.e2_push-atop-strong-run-continues_1d`
Measure: `measure.py`
