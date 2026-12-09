---
plan: 115-01.g1_swing-scaled-choppy-depth-slide_1d
idea: 115-01.g1_swing-scaled-choppy-depth-slide
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (6256 of 6256; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short gain vs coin drift, 10 bars: 0.0175407; t of the weighted mean, day-clustered: 1.5018 (threshold: confirm if t >= 2 with deepest-minus-shallowest fifth < 0; reject if t <= -2)
- Supporting check: deepest fifth minus shallowest fifth, mean excess 10-bar return: -0.017201, passed: True
- Counts: grid cases with a nonzero forecast in the choppy regime: 604, days of the cases: 251
- Decided by: The weighted short gain's t lies between -2 and 2.
- Reading: Situation = raw depth < 0 (close below its 30-day closing high) with forecast < 0 (short); coin drift = mean of non-overlapping 10-bar returns on each window's grid over all its windows; t clusters weighted deviations by UTC day (sum per day, SE = sqrt(G/(G-1) * sum of squared day sums)); fifths = floor(n/5) cases (at least 1) at each end of the cases sorted by |forecast|, unweighted mean excess return; the plan's 'fewer than 100 grid cases' is applied as the minimum count (not observable).
- Size: unusual move -1.10 % (t -1.30, the cases of one day together: 339 days) per case over 10 bars, -0.072 of the coin's usual move (16.53 %); normal drift in its direction -1.50 %, total -2.60 %; 479 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.502 (not below 1), 251 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261208_r01_run/plans/115-01.g1_swing-scaled-choppy-depth-slide_1d.md`
Record: `steps_cards/04_backtest/night20261208_r01_run/backtests/115-01.g1_swing-scaled-choppy-depth-slide_1d`
Measure: `measure.py`
