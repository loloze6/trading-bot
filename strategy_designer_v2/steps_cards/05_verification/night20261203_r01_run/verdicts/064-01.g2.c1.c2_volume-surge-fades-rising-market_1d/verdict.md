---
plan: 064-01.g2.c1.c2_volume-surge-fades-rising-market_1d
idea: 064-01.g2.c1.c2_volume-surge-fades-rising-market
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (3795 of 3795; 90 % needed).
Evidence:
- Main measure: slope of 5-bar excess return on forecast, rising agitated grid bars: 0.000250854; OLS t, day-clustered: 0.435168 (threshold: confirm: slope > 0 with t >= 2 (and timing > 0); reject: slope < 0 with t <= -2)
- Supporting check: book's mean daily gain minus market-rise part, regime days: -0.000356934, passed: False
- Counts: grid cases in the regime: 740, distinct days: 320
- Decided by: The slope has |t| < 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.435 (below 1), 740 cases (30 needed).
- Reading: Excess return uses the coin's mean 5-bar return on the non-overlapping grid of all its windows; slope is OLS with intercept of excess on the forecast column with CR1 day-clustered t; timing uses postRebalance_current_allocation times next close-to-close return on rising-agitated coin-days, averaged per day across coins; the plan's minimum counts are applied as 'not observable'.
- Size: unusual move +0.11 % (t 0.16, the cases of one day together: 322 days) per case over 5 bars, -0.004 of the coin's usual move (11.18 %); normal drift in its direction +0.18 %, total +0.29 %; 396 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.435 (below 1), 740 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r01_run/plans/064-01.g2.c1.c2_volume-surge-fades-rising-market_1d.md`
Record: `steps_cards/04_backtest/night20261203_r01_run/backtests/064-01.g2.c1.c2_volume-surge-fades-rising-market_1d`
Measure: `measure.py`
