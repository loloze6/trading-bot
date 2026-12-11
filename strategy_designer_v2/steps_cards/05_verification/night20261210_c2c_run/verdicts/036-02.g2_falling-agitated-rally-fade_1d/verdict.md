---
plan: 036-02.g2_falling-agitated-rally-fade_1d
idea: 036-02.g2_falling-agitated-rally-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1357 of 1357; 90 % needed).
Evidence:
- Main measure: mean unusual short gain over 3 bars (forward return minus coin drift, sign flipped), before costs: 0.00312323; t of the mean, cases of one day summed: 0.370239 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2)
- Supporting check: mean unusual short gain, larger-|forecast| half minus smaller half: -0.00190235, passed: False
- Counts: cases: 185, distinct days: 98
- Decided by: Inconclusive: the t of the mean unusual short gain lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.370 (below 1), 185 cases (30 needed).
- Reading: Situation is a positive raw scaled 3-day return with a short forecast; regime cases are bars with regime_trend 'falling' and regime_agitation 'agitated' on each window's 3-bar grid from its first row; the coin's drift is the mean of its non-overlapping 3-bar grid returns over all its windows; the supporting check splits cases into |forecast| strictly above the median versus at or below it (an empty half fails the check); the plan's 'fewer than 30 cases or 20 distinct days' is reported as not observable.
- Size: unusual move +0.18 % (t 0.29, the cases of one day together: 170 days) per case over 3 bars, 0.022 of the coin's usual move (8.96 %); normal drift in its direction -0.37 %, total -0.19 %; 296 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.370 (below 1), 185 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/036-02.g2_falling-agitated-rally-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/036-02.g2_falling-agitated-rally-fade_1d`
Measure: `measure.py`
