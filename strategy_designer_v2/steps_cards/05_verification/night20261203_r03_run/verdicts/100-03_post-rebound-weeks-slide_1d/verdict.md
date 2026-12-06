---
plan: 100-03_post-rebound-weeks-slide_1d
idea: 100-03_post-rebound-weeks-slide
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (1409 of 1409; 90 % needed).
Evidence:
- Main measure: mean excess short 18-bar return over cases (vs coin's normal 18-bar drift), before costs: -0.00608062; t clustered by day: -0.30953 (threshold: confirm if t >= 2 with the supporting check passing; reject if t <= -2)
- Supporting check: mean excess short return, larger |forecast| half minus smaller half: 0.0758129, passed: True
- Counts: cases: 187, distinct case days: 141
- Decided by: t is between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction -0.310 (below 1), 141 cases (30 needed).
- Reading: Cases are the first short bet (short forecast size rising >= 2 points from its lowest since the last bet) in each 18-bar grid cell of each window, needing a full 18-bar return in the window; drift is the coin's mean 18-bar return on the non-overlapping grid of all its windows; the day-clustered t uses a G/(G-1) correction; the larger half is |forecast| strictly above the median, the smaller half at or below it.
- Size: unusual move -0.61 % (t -0.31, the cases of one day together: 141 days) per case over 18 bars, 0.037 of the coin's usual move (19.36 %); normal drift in its direction -2.30 %, total -2.91 %; 187 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.310 (below 1), 141 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r03_run/plans/100-03_post-rebound-weeks-slide_1d.md`
Record: `steps_cards/04_backtest/night20261203_r03_run/backtests/100-03_post-rebound-weeks-slide_1d`
Measure: `measure.py`
