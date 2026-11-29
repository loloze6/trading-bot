---
plan: 091-02_spike-give-back-after-first-day_1d
idea: 091-02_spike-give-back-after-first-day
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual move per short case over 3 bars (fall positive), drift removed: 0.00189137; t (cases of one day pooled): 0.679335 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2)
- Supporting check: larger-half minus smaller-half mean unusual move, by forecast size (Welch t 1.841): 0.00567782, passed: True
- Counts: cases: 3016, distinct days: 1034
- Decided by: Inconclusive rule: the results meet neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction +0.679 (below 1), 3016 cases (30 needed).
- Reading: A case is the first short bet (forecast magnitude rising >= 2 from its lowest level on the short side since the last bet) in each 3-bar grid cell from each window's first row, its return taken from that bar's close; drift is per coin over all its windows; the main t sums deviations per day with a D/(D-1) factor; halves are by rank of |forecast| (middle case dropped if odd); the falling profile is the recorded regime not 'chop'; a minimum count not reached gives 'not observable'.
- Size: unusual move +0.19 % (t 0.68, the cases of one day together: 1034 days) per case over 3 bars, 0.017 of the coin's usual move (9.13 %); normal drift in its direction -0.26 %, total -0.07 %; 3016 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.679 (below 1), 3016 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_spike_run/plans/091-02_spike-give-back-after-first-day_1d.md`
Record: `steps_cards/04_backtest/night11_spike_run/backtests/091-02_spike-give-back-after-first-day_1d`
Measure: `measure.py`
