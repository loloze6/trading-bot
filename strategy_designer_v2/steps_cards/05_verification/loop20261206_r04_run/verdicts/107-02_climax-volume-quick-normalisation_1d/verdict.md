---
plan: 107-02_climax-volume-quick-normalisation_1d
idea: 107-02_climax-volume-quick-normalisation
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (317 of 317; 90 % needed).
Evidence:
- Main measure: mean unusual 5-bar move over the bets (long): 0.00442587; t of the mean, cases of one day taken together: 0.394598 (threshold: confirm: mean > 0 with t >= 2 (day-clustered) and upper-minus-lower > 0; reject: mean < 0 with t <= -2)
- Supporting check: upper-half minus lower-half mean unusual move (split at median forecast): None, passed: False
- Counts: cases: 112, distinct days: 94
- Decided by: Inconclusive rule: the t of the mean unusual move lies between -2 and 2 (or cannot be computed). No effect (common/verdicts.md): t in the idea's direction +0.395 (below 1), 112 cases (30 needed).
- Reading: The situation is a day with volume >= 2x its prior 20-bar mean 1 to 4 bars back with every close since at or above that day's low, falling back to the component's raw value > 0 where the window's first bars lack the 20-bar history; a case is the first bet of each 5-bar grid cell (rise of the long forecast of >= 2 points from its lowest level since the last bet, from 0 after a flat); the upper half is cases with forecast above the median, the lower half at or below it; the t sums deviations per calendar day with a D/(D-1) correction; the minimum counts, when missed, give 'not observable'.
- Size: unusual move +0.44 % (t 0.40, the cases of one day together: 94 days) per case over 5 bars, 0.019 of the coin's usual move (11.92 %); normal drift in its direction +0.49 %, total +0.94 %; 112 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.395 (below 1), 112 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261206_r04_run/plans/107-02_climax-volume-quick-normalisation_1d.md`
Record: `steps_cards/04_backtest/loop20261206_r04_run/backtests/107-02_climax-volume-quick-normalisation_1d`
Measure: `measure.py`
