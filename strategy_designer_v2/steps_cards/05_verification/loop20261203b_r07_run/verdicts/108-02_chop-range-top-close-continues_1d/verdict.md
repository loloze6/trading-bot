---
plan: 108-02_chop-range-top-close-continues_1d
idea: 108-02_chop-range-top-close-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (321 of 321; 90 % needed).
Evidence:
- Main measure: mean 5-bar excess return over the coin's holding baseline, forecast > 0 grid bars: -0.00888514; t of the mean, cases grouped per day: -0.776119 (threshold: confirm: mean > 0 with t >= 2 (and correlation > 0); reject: mean < 0 with t <= -2)
- Supporting check: Pearson correlation forecast vs 5-bar excess return: -0.110079, passed: False
- Counts: non-overlapping cases: 59, distinct days: 49
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive. No effect (common/verdicts.md): t in the idea's direction -0.776 (below 1), 59 cases (30 needed).
- Reading: Situation recomputed from prices as the close's position in the 30-bar high-low range (current bar included) at or above 0.8 (2*pos-1 >= 0.6) with forecast > 0, on active bars where 30 bars of the window exist; cases are the window's 5-bar grid bars (positions 0,5,10,...) with forecast > 0 and a full 5-bar forward return inside the window, the baseline is the coin's mean 5-bar return on that grid over all its windows, the t is the mean over a day-clustered standard error (deviations summed per UTC day, G/(G-1) correction), and the plan's 'fewer than 30 cases on at least 20 days' is read as minimum counts of 30 cases and 20 distinct days.
- Size: unusual move -0.75 % (t -0.88, the cases of one day together: 90 days) per case over 5 bars, -0.052 of the coin's usual move (11.22 %); normal drift in its direction +1.00 %, total +0.25 %; 99 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.776 (below 1), 59 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r07_run/plans/108-02_chop-range-top-close-continues_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r07_run/backtests/108-02_chop-range-top-close-continues_1d`
Measure: `measure.py`
