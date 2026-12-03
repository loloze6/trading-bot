---
plan: 039-01_agitated-swing-fall-low-close-rebound_1d
idea: 039-01_agitated-swing-fall-low-close-rebound
fit: adapted
status: inconclusive
---
Situation check: 99 % of the active bars match the plan's situation and side
Evidence:
- Main measure: slope of next-day return minus coin mean, on forecast, forecast > 0, day-summed cases: 0.00011124; t of the OLS slope: 1.2782 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: book mean daily return before costs minus gain from market's rise: 0.000380256, passed: True
- Counts: days with a positive forecast: 2105, days in the regression: 2086
- Decided by: The slope's t lies between -2 and 2 (inconclusive rule).
- Reading: Situation = raw FallCloseLocation value > 0 on a bar whose close is below the previous close (first bar of a window judged on the raw value alone) with regime not 'chop', long side; same-day cases are summed into one case by summing their forecasts and their excess next-day returns, then an OLS slope with intercept is fitted across days; the 100-day minimum counts distinct days with any coin's forecast above 0; the book's return before costs is the position held times the coin's next-bar return, averaged over coins each day.
- Size: unusual move +0.09 % (t 0.56, the cases of one day together: 1605 days) per case over 1 bars, 0.018 of the coin's usual move (4.79 %); normal drift in its direction +0.11 %, total +0.20 %; 5799 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.278 (not below 1), 2086 cases (30 needed)
Plan: `steps_cards/03_test_plan/night7_steadydecline_run/plans/039-01_agitated-swing-fall-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/night7_steadydecline_run/common/backtests/039-01_agitated-swing-fall-low-close-rebound_1d`
Measure: `measure.py`
