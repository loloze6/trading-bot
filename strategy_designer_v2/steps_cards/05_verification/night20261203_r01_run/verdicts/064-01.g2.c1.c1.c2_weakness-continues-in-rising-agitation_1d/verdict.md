---
plan: 064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation_1d
idea: 064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (1751 of 1751; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean short-side 5-bar excess return (forward return minus coin's normal 5-bar drift, sign flipped): 0.00264244; t of the weighted mean, cases on the same day summed: 0.222826 (threshold: confirm: weighted mean > 0 with t >= 2 and supporting check passes; reject: weighted mean < 0 with t <= -2; else inconclusive; at least 30 independent case-days)
- Supporting check: mean excess, larger-|forecast| half minus smaller half: -0.0387547, passed: False
- Counts: independent case-days: 169, cases: 333
- Decided by: t between -2 and 2: inconclusive rule. No effect (common/verdicts.md): t in the idea's direction +0.223 (below 1), 169 cases (30 needed).
- Reading: Cases are grid bars (positions 0,5,10,... of each window) with forecast < 0 and a 5-bar forward close in the same window; the weighted mean's t uses per-day sums of weighted deviations (clustered by calendar day); the median split puts |forecast| > median in the larger half and <= median in the smaller, with unweighted half means; fewer than 30 case-days is reported as 'not observable' per the workflow's minimum-count rule.
- Size: unusual move +1.48 % (t 1.84, the cases of one day together: 251 days) per case over 5 bars, 0.120 of the coin's usual move (11.18 %); normal drift in its direction -0.76 %, total +0.73 %; 377 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.223 (below 1), 169 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c1.c2_weakness-continues-in-rising-agitation_1d`
Measure: `measure.py`
