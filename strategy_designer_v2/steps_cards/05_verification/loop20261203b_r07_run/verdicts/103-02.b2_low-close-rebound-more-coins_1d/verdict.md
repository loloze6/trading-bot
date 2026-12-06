---
plan: 103-02.b2_low-close-rebound-more-coins_1d
idea: 103-02.b2_low-close-rebound-more-coins
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (968 of 968; 90 % needed).
Evidence:
- Main measure: slope of excess next-day return on forecast (forecast > 0), day-clustered t: 0.000670159; day-clustered OLS slope t: 1.32509 (threshold: confirm: t >= 2 with supporting check passing; reject: t <= -2)
- Supporting check: mean excess next-day return on the top third of forecasts > 0: 0.00828383, passed: True
- Counts: cases (bars with a forecast above 0): 962, distinct days: 661
- Decided by: The slope's t lies between -2 and 2.
- Reading: Down day = close below the previous close of the same window (the detector's ret1 is not recorded, so it is recomputed from prices; a window's first bar, without a previous close in the record, is left out of the situation check); the slope is a pooled OLS of excess next-day return on forecast over all coins, with CR1 day-clustered standard errors; 'the third with the largest forecasts' is the top floor(n/3) cases by forecast; the plan's 'fewer than 100 cases or 50 days' rule is applied as the minimum count, giving 'not observable'.
- Size: unusual move +0.38 % (t 1.51, the cases of one day together: 504 days) per case over 1 bars, 0.080 of the coin's usual move (4.73 %); normal drift in its direction +0.18 %, total +0.56 %; 694 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.325 (not below 1), 962 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/103-02.b2_low-close-rebound-more-coins_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/103-02.b2_low-close-rebound-more-coins_1d`
Measure: `measure.py`
