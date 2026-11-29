---
plan: 091-02_monthly-loss-depth-low-rebound_1d
idea: 091-02_monthly-loss-depth-low-rebound
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: t of the OLS slope of 5-bar excess return on forecast (day-clustered): 1.5856; day-clustered OLS slope t: 1.5856 (threshold: t >= 2 confirms (with mean excess > 0), t <= -2 rejects, otherwise inconclusive)
- Supporting check: mean excess 5-bar return over the cases above 0: -7.3253e-05, passed: False
- Counts: independent cases: 1377, distinct days: 352
- Decided by: The slope's t is between -2 and 2 (inconclusive rule).
- Reading: Situation computed per window as (close / min of last 30 closes incl. bar t - 1) x 100 <= 5 with long side forecast > 0, on bars with 30 in-window closes (earlier bars cannot be rebuilt from the record and are left out of the check); cases are grid bars 0,5,10,... of each window with regime mean_reversion, forecast > 0 and a 5-bar return inside the window; the coin's drift is the mean 5-bar return on that grid over all its windows; 'cases from the same day summed into one' is read as an OLS slope of excess return on forecast with its standard error clustered by UTC day (scores summed per day, G/(G-1) correction); minimum counts not reached give 'not observable'.
- Size: unusual move -0.27 % (t -0.62, the cases of one day together: 790 days) per case over 5 bars, -0.009 of the coin's usual move (12.57 %); normal drift in its direction +0.55 %, total +0.28 %; 1800 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.586 (not below 1), 1377 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_lowrebound_run/plans/091-02_monthly-loss-depth-low-rebound_1d.md`
Record: `steps_cards/04_backtest/night11_lowrebound_run/backtests/091-02_monthly-loss-depth-low-rebound_1d`
Measure: `measure.py`
