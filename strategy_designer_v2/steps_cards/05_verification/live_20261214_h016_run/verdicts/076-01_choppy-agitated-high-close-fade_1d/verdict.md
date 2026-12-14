---
plan: 076-01_choppy-agitated-high-close-fade_1d
idea: 076-01_choppy-agitated-high-close-fade
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (884 of 884; 90 % needed).
Evidence:
- Main measure: |forecast|-weighted mean next-day short excess gain (vs coin mean daily return): 0.00340429; t of weighted mean, cases summed per day: 1.28263 (threshold: confirm: mean > 0 with t >= 2 and supporting check passed; reject: mean < 0 with t <= -2)
- Supporting check: mean signed excess gain, top third minus bottom third by |forecast|: 0.010232, passed: True
- Counts: distinct case days: 606, cases: 881, cases per third: 293
- Decided by: The t lies between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule.
- Reading: Situation computed from prices as 2*(close-low)/(high-low)-1 > 0 with a short forecast; regime read as regime_trend=='choppy' and regime_agitation=='agitated'; the t is a day-clustered standard error of the weighted mean (weighted deviations summed per UTC day, J/(J-1) correction); thirds are the floor(n/3) cases with the largest and smallest |forecast| (stable sort), compared on unweighted means; a shortfall of the 100-case-day minimum is reported as 'not observable'.
- Size: unusual move +0.46 % (t 1.87, the cases of one day together: 390 days) per case over 1 bars, 0.093 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total +0.31 %; 542 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.283 (not below 1), 293 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/076-01_choppy-agitated-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/076-01_choppy-agitated-high-close-fade_1d`
Measure: `measure.py`
