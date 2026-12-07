---
plan: 103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d
idea: 103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (3349 of 3349; 90 % needed).
Evidence:
- Main measure: Welch t of old-stretch (age>=21) minus young-stretch (age<=10) mean 10-bar return above drift: 0.0198572; Welch t: 0.98928 (threshold: confirm if t >= 2 with old mean above drift; reject if t <= -2; at least 30 old and 30 young cases)
- Supporting check: old cases' mean 10-bar return minus drift above 0: 0.0193671, passed: True
- Counts: old cases: 187, young cases: 65
- Decided by: Welch t of old minus young is 0.99, between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.989 (below 1), 65 cases (30 needed).
- Reading: Cases are grid bars (0, 10, 20, ... of each window, with the bar 10 ahead in the same window) where regime_trend is 'falling' and regime_agitation is 'agitated' and the age is recorded; young means a raw age of 10 or less as written; drift is the coin's mean 10-bar return on the same grid over all its windows; the plan's 30-case minimum, when unmet, gives 'not observable'.
- Size: unusual move +1.39 % (t 0.72, the cases of one day together: 91 days) per case over 10 bars, 0.097 of the coin's usual move (14.68 %); normal drift in its direction +0.70 %, total +2.09 %; 138 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.989 (below 1), 65 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/common/backtests/103-03.b1.e2.e1.e1_stretch-age-ten-day-rebound_1d`
Measure: `measure.py`
