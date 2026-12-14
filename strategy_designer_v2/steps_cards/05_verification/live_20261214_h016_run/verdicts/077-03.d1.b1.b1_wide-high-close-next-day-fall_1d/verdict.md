---
plan: 077-03.d1.b1.b1_wide-high-close-next-day-fall_1d
idea: 077-03.d1.b1.b1_wide-high-close-next-day-fall
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (884 of 884; 90 % needed).
Evidence:
- Main measure: mean unusual move in the short direction over 1 bar (fraction): 0.00432498; t with cases of one day summed: 1.5108 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual move of most-negative-forecast third minus least-negative third > 0: 0.000699047, passed: True
- Counts: independent case-days: 370, cases: 513
- Decided by: The t lies between -2 and 2.
- Reading: Cases are short bets (forecast magnitude rising >= 2 points from its lowest short level since the last bet) on bars with regime_trend 'choppy' and regime_agitation 'agitated'; the t is cluster-by-day; the thirds use floor(n/3) cases each sorted by forecast; and a shortfall of the plan's 30 case-days is reported as 'not observable'.
- Size: unusual move +0.43 % (t 1.51, the cases of one day together: 370 days) per case over 1 bars, 0.082 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total +0.28 %; 513 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.511 (not below 1), 370 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/077-03.d1.b1.b1_wide-high-close-next-day-fall_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/077-03.d1.b1.b1_wide-high-close-next-day-fall_1d`
Measure: `measure.py`
