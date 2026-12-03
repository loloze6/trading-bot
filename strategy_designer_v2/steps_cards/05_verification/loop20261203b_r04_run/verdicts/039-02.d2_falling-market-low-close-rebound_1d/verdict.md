---
plan: 039-02.d2_falling-market-low-close-rebound_1d
idea: 039-02.d2_falling-market-low-close-rebound
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling agitated (2432 of 2432; 90 % needed).
Evidence:
- Main measure: t of the mean over calendar days of the summed timing gain forecast/10 x (next-day return - coin mean daily return): -0.000597713; t of the mean over days: -0.158975 (threshold: confirm if t >= 2 (with supporting check passed); reject if t <= -2; else inconclusive)
- Supporting check: top-third minus bottom-third mean next-day excess return (Welch t >= 1, positive): -0.00136958, passed: False
- Counts: distinct in-regime days with a nonzero forecast: 982, days in the main measure: 972, in-regime bars in the main measure: 2407, top third bars: 802, bottom third bars: 803
- Decided by: The main measure's t lies between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.159 (below 1), 802 cases (30 needed).
- Reading: Timing-gain days are the calendar days holding at least one falling-agitated bar with a recorded forecast and a next-day return (zero forecasts add 0); the coin's mean daily return is the mean of all its 1-bar returns inside windows across all windows; thirds of the forecast are equal-size rank thirds of the in-regime bars sorted by forecast (stable order); the minimum count is the distinct UTC days with an in-regime bar whose forecast is nonzero; the situation check expects the forecast sign opposite to the sign of close_loc's raw range position (recomputed from prices where not recorded).
- Size: unusual move +0.01 % (t 0.07, the cases of one day together: 782 days) per case over 1 bars, 0.002 of the coin's usual move (4.73 %); normal drift in its direction -0.00 %, total +0.01 %; 1625 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.159 (below 1), 802 cases (30 needed)
Plan: `steps_cards/03_test_plan/loop20261203b_r04_run/plans/039-02.d2_falling-market-low-close-rebound_1d.md`
Record: `steps_cards/04_backtest/loop20261203b_r04_run/backtests/039-02.d2_falling-market-low-close-rebound_1d`
Measure: `measure.py`
