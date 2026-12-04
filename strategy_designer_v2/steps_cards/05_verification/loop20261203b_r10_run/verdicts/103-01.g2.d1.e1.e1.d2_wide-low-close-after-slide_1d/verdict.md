---
plan: 103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide_1d
idea: 103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy calm (1009 of 1009; 90 % needed).
Evidence:
- Main measure: t of the slope of 2-day excess return on forecast (day-clustered): 0.000736219; slope t, day-clustered: 1.4964 (threshold: confirm if t >= 2 with forecast-weighted mean excess > 0; reject if t <= -2)
- Supporting check: forecast-weighted mean 2-day excess return > 0: 0.00561565, passed: True
- Counts: cases: 501, distinct days: 330
- Decided by: The slope's t lies between -2 and 2.
- Reading: Situation bars are those with a 10-day close return below 0 (bars whose t-10 lies outside the window are left out) and a positive recorded wide_low_day raw value (recomputed from prices where not recorded), on the long side; the coin's mean 2-day return is taken over all its non-overlapping grid bars of all windows; the slope's t uses OLS with an intercept and day-clustered (cases of one day summed, CR1) standard errors; and the plan's 'fewer than 30 cases / 20 days' rule is reported as 'not observable' per the workflow.
- Size: unusual move +0.20 % (t 0.53, the cases of one day together: 321 days) per case over 2 bars, 0.032 of the coin's usual move (7.02 %); normal drift in its direction +0.18 %, total +0.38 %; 416 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.496 (not below 1), 501 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r10_run/plans/103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r10_run/backtests/103-01.g2.d1.e1.e1.d2_wide-low-close-after-slide_1d`
Measure: `measure.py`
