---
plan: 060-02_falling-calm-low-to-close-fade_1d
idea: 060-02_falling-calm-low-to-close-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (1654 of 1654; 90 % needed).
Evidence:
- Main measure: mean next-day excess return of the short cases, signed for the short side: -0.000258086; day-clustered t of the mean: -0.150533 (threshold: confirm: mean > 0 with t >= 2 and positive slope; reject: mean < 0 with t <= -2)
- Supporting check: OLS slope of signed next-day excess return on abs(forecast): -0.00081169, passed: False
- Counts: distinct case days: 774, cases: 1653
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.151 (below 1), 774 cases (30 needed).
- Reading: Situation = regime_trend 'falling' and regime_agitation 'calm' and recorded push (recomputed from prices where not recorded) >= 1.0 with forecast < 0; the t is the day-clustered t (deviations from the mean summed per UTC day, with a G/(G-1) correction); the plan's 'fewer than 30 case days' is reported as not observable as the workflow requires; cases on a window's last bar have no next-day return and are left out.
- Size: unusual move +0.09 % (t 0.51, the cases of one day together: 631 days) per case over 1 bars, 0.018 of the coin's usual move (4.73 %); normal drift in its direction -0.07 %, total +0.02 %; 1261 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.151 (below 1), 774 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/060-02_falling-calm-low-to-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/060-02_falling-calm-low-to-close-fade_1d`
Measure: `measure.py`
