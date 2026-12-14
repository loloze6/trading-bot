---
plan: 062-02_falling-agitated-swing-scaled-close-fade_1d
idea: 062-02_falling-agitated-swing-scaled-close-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (1285 of 1285; 90 % needed).
Evidence:
- Main measure: t over days of the |forecast|-weighted, per-day summed short next-day excess return (regime bars, forecast < 0): 0.0182702; t of the mean over days: 0.327888 (threshold: confirm: t >= 2 with larger-minus-smaller half > 0 and >= 100 short bars; reject: t <= -2)
- Supporting check: mean short excess return, |forecast| above median minus at or below median: 0.0058031, passed: True
- Counts: short bars in the regime: 1277, days: 551
- Decided by: Main t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction +0.328 (below 1), 551 cases (30 needed).
- Reading: Per-day value = sum over coins of |forecast| x short next-day excess return (coin mean over all its windows), t of its mean over days with a short bar; larger half = |forecast| strictly above the median, smaller half = at or below it, unweighted means; the plan's 'fewer than 100 short bars' is treated as a minimum count (not observable).
- Size: unusual move +0.06 % (t 0.22, the cases of one day together: 396 days) per case over 1 bars, 0.013 of the coin's usual move (5.26 %); normal drift in its direction -0.11 %, total -0.05 %; 822 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.328 (below 1), 551 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261210_c2c_run/plans/062-02_falling-agitated-swing-scaled-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2c_run/backtests/062-02_falling-agitated-swing-scaled-close-fade_1d`
Measure: `measure.py`
