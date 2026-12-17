---
plan: 134-02_burst-fall-rebounds_1h
idea: 134-02_burst-fall-rebounds
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 48-bar return of cases over the coin's normal 48-bar drift: -0.00118812; t of the mean, cases of one day pooled: -0.724883 (threshold: confirm: mean > 0 with day-pooled t >= 2 and check passing; reject: mean < 0 with t <= -2)
- Supporting check: mean excess of cases with forecast above the cases' median minus below it: -0.00342953, passed: False
- Counts: distinct days with cases: 2094, cases: 5007
- Decided by: The t of the mean excess 48-bar return lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.725 (below 1), 2094 cases (30 needed).
- Reading: A case is the first long bet (forecast rise of at least 2 points from its low since the last bet) in each 48-bar grid cell of a window; the day-pooled t sums the cases' deviations per UTC day of the signal bar; cases tied at the median forecast are left out of the supporting check; fewer than 30 days gives 'not observable'.
- Size: unusual move -0.12 % (t -0.73, the cases of one day together: 2094 days) per case over 48 bars, -0.013 of the coin's usual move (8.19 %); normal drift in its direction +0.25 %, total +0.14 %; 5007 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.725 (below 1), 2094 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_volume_run/plans/134-02_burst-fall-rebounds_1h.md`
Record: `steps_cards/04_backtest/n1217_volume_run/backtests/134-02_burst-fall-rebounds_1h`
Measure: `measure.py`
