---
plan: 098-02_close-stretch-above-low-fade_1d
idea: 098-02_close-stretch-above-low-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (2511 of 2511; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on the stretch (in-regime coin-days): -0.000100792; day-clustered OLS t: -0.464705 (threshold: confirm: slope < 0 with t <= -2 (and mean timing gain > 0); reject: slope > 0 with t >= +2; |t| < 2 inconclusive)
- Supporting check: mean timing gain (position x next-day excess return): -0.000484781, passed: False
- Counts: in-regime coin-days: 2512, distinct days: 1249
- Decided by: Inconclusive rule: |t| < 2, the slope cannot be told from zero. No effect (common/verdicts.md): t in the idea's direction +0.465 (below 1), 1249 cases (30 needed).
- Reading: Situation taken as raw stretch > 0 (close above the low; prices used where the raw value is unrecorded) with a short forecast; in-regime means regime_trend 'choppy' and regime_agitation 'calm'; the slope's t is clustered by UTC day (day-summed score contributions, G/(G-1) correction); the timing gain is averaged over the same in-regime coin-days; the plan's minimum counts, if missed, give 'not observable'.
- Size: unusual move -0.05 % (t -0.22, the cases of one day together: 624 days) per case over 1 bars, -0.006 of the coin's usual move (4.63 %); normal drift in its direction -0.07 %, total -0.12 %; 1006 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.465 (below 1), 1249 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r02_run/plans/098-02_close-stretch-above-low-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r02_run/backtests/098-02_close-stretch-above-low-fade_1d`
Measure: `measure.py`
