---
plan: 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h
idea: 133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (7918 of 7918; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-signed 3-bar excess return (vs coin mean 3-bar return), day-clustered: 0.00157756; t of the weighted mean, cases of one day taken together: 1.14761 (threshold: t >= 2 confirms (with supporting check), t <= -2 rejects, otherwise inconclusive; at least 30 days with cases)
- Supporting check: mean signed excess, top half minus bottom half of |forecast|: 0.00644044, passed: True
- Counts: days with cases: 978, cases: 2916
- Decided by: The t lies between -2 and 2.
- Reading: Situation = close below the lowest low of the 6 prior bars (recorded depth value where present, else recomputed from lows), side short; the day-clustered t is the weighted mean over its cluster-robust standard error (per-UTC-day sums of weighted deviations, G/(G-1) correction); halves split by sorting |forecast| descending, top floor(n/2) vs bottom floor(n/2), the middle case dropped when n is odd; fewer than 30 days with cases is returned as not observable per the workflow.
- Size: unusual move +0.13 % (t 1.34, the cases of one day together: 1509 days) per case over 3 bars, 0.037 of the coin's usual move (3.59 %); normal drift in its direction -0.07 %, total +0.06 %; 5908 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.148 (not below 1), 978 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_fast4h_run/plans/133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h.md`
Record: `steps_cards/04_backtest/n1217_fast4h_run/backtests/133-01.c1.g2.b1.b2.g1_calm-heavy-breakdown-continuation_4h`
Measure: `measure.py`
