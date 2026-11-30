---
plan: 036-02.g1_falling-agitated-rally-fades_1d
idea: 036-02.g1_falling-agitated-rally-fades
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 3-bar move in the short direction per case: -0.006802; t of the mean, cases clustered by day: -0.774372 (threshold: confirm: mean > 0 with t >= 2.0 and check > 0; reject: mean < 0 with t <= -2.0; at least 30 distinct case days)
- Supporting check: mean unusual move of larger |forecast| half minus smaller half: -0.0349247, passed: False
- Counts: cases: 129, distinct case days: 78
- Decided by: The clustered t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.774 (below 1), 78 cases (30 needed).
- Reading: Falling agitated is read from the recorded regime (mean_reversion passes both vetoes); a case is the first short bet (forecast rise of >= 2 points on the short side) in each 3-bar grid cell, its move taken from that bar's close; the check splits cases with |forecast| >= median as the larger half and < median as the smaller; the 30-day minimum maps to 'not observable'.
- Size: unusual move -0.68 % (t -0.78, the cases of one day together: 78 days) per case over 3 bars, -0.081 of the coin's usual move (8.52 %); normal drift in its direction -0.31 %, total -0.99 %; 129 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.774 (below 1), 78 cases (30 needed)
Plan: `steps_cards/03_test_plan/b23_proof_run/plans/036-02.g1_falling-agitated-rally-fades_1d.md`
Record: `steps_cards/04_backtest/b23_proof_run/backtests/036-02.g1_falling-agitated-rally-fades_1d`
Measure: `measure.py`
