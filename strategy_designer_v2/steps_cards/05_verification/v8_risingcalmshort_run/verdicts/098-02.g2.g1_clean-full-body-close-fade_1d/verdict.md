---
plan: 098-02.g2.g1_clean-full-body-close-fade_1d
idea: 098-02.g2.g1_clean-full-body-close-fade
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (46 of 46; 90 % needed).
Evidence:
- Main measure: mean unusual 3-bar fall after signal bars (forecast to -2 or below from flat): 0.00514744; t of the mean, cases of one day summed: 0.593624 (threshold: mean > 0 with t >= 2 over at least 30 cases (confirm); mean < 0 with t <= -2 over at least 30 cases (reject))
- Supporting check: Spearman correlation of |forecast| with the unusual fall: -0.208396, passed: False
- Counts: cases: 43, days: 40
- Decided by: The t lies between -2 and 2 (or cannot be computed), meeting neither the confirm nor the reject rule. No effect (common/verdicts.md): t in the idea's direction +0.594 (below 1), 43 cases (30 needed).
- Reading: A signal bar is a bar with forecast <= -2 whose previous bar in the window had forecast 0 (a window's first bar counts as coming from flat), the first such bar per 3-bar grid cell from the window's first row is kept, the situation is close location >= 0.95 and an up body >= 0.9 of the range (recorded raw values where present, else from prices), drift is the mean of each coin's non-overlapping 3-bar returns over all its windows, the forecast's size is its absolute value, and the day-clustered t uses per-day sums of deviations with a D/(D-1) correction.
- Size: unusual move +0.51 % (t 0.60, the cases of one day together: 40 days) per case over 3 bars, 0.058 of the coin's usual move (8.91 %); normal drift in its direction -0.42 %, total +0.09 %; 43 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.594 (below 1), 43 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8_risingcalmshort_run/plans/098-02.g2.g1_clean-full-body-close-fade_1d.md`
Record: `steps_cards/04_backtest/v8_risingcalmshort_run/backtests/098-02.g2.g1_clean-full-body-close-fade_1d`
Measure: `measure.py`
