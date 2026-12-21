---
plan: 133-02.g2.g2_small-trade-rise-continues_1d
idea: 133-02.g2.g2_small-trade-rise-continues
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean excess 10-bar return of the bets over the coin's normal drift: 0.00203341; t of the mean, cases of one day summed: 0.312391 (threshold: confirm: t >= 2 over >= 30 independent days with slope > 0; reject: t <= -2 over >= 30 independent days)
- Supporting check: OLS slope of excess return on forecast size: -0.00205395, passed: False
- Counts: independent days of cases: 1034, cases: 1792
- Decided by: A t strictly between -2 and 2 is inconclusive. No effect (common/verdicts.md): t in the idea's direction +0.312 (below 1), 1034 cases (30 needed).
- Reading: Bars whose 3-bar rise or trade-size ratio cannot be computed inside their window are left out of the situation check; a bet is a rise of the long forecast of at least 2 points from its lowest level since the last bet (from 0 after a flat), the first bet of each 10-bar grid cell (counted from the window's first row) is the case, the case's forecast size is the forecast on its signal bar, the drift is the coin's mean 10-bar return on the same grid over all its windows, and the day-clustered t uses a D/(D-1) correction.
- Size: unusual move +0.20 % (t 0.31, the cases of one day together: 1034 days) per case over 10 bars, 0.010 of the coin's usual move (16.98 %); normal drift in its direction +1.23 %, total +1.44 %; 1792 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.312 (below 1), 1034 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1217_tradesize_run/plans/133-02.g2.g2_small-trade-rise-continues_1d.md`
Record: `steps_cards/04_backtest/n1217_tradesize_run/backtests/133-02.g2.g2_small-trade-rise-continues_1d`
Measure: `measure.py`
