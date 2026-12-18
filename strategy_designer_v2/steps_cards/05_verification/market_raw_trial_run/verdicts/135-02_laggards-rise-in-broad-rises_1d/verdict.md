---
plan: 135-02_laggards-rise-in-broad-rises_1d
idea: 135-02_laggards-rise-in-broad-rises
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: forecast-weighted mean 5-bar excess return (vs coin's normal 5-bar drift), in-regime grid bars with forecast > 0: 0.010635; t of the weighted mean, cases summed per day: 0.952267 (threshold: confirm: > 0 with t >= 2 over >= 30 independent days; reject: < 0 with t <= -2)
- Supporting check: gap-weighted mean excess 5-bar return, in-regime gap>0 minus out-of-regime gap>0 (Welch t): 0.0208197, passed: True
- Counts: independent days with a positive forecast: 136, in-regime grid cases with forecast > 0: 935, in-regime grid bars with gap > 0: 856, out-of-regime grid bars with gap > 0: 3737
- Decided by: The result meets neither the confirm nor the reject rule (any other result is inconclusive). No effect (common/verdicts.md): t in the idea's direction +0.952 (below 1), 935 cases (30 needed).
- Reading: Breadth is rebuilt over the coin plus its other-coin columns (up/down by daily close change, mean of 10 days), falling back to the recorded regime where 10 days of history are missing for the situation check; 'top third' of the other coins is the ceil(n/3) largest 10-day log moves; the main t clusters weighted deviations by day; the supporting groups use the rebuilt breadth and gap, and the Welch t uses each group's weighted-mean standard error; fewer than 30 independent days is reported as not observable.
- Size: unusual move +0.20 % (t 0.32, the cases of one day together: 359 days) per case over 5 bars, 0.019 of the coin's usual move (12.50 %); normal drift in its direction +0.92 %, total +1.12 %; 1258 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.952 (below 1), 935 cases (30 needed)
Plan: `steps_cards/03_test_plan/market_raw_trial_run/plans/135-02_laggards-rise-in-broad-rises_1d.md`
Record: `steps_cards/04_backtest/market_raw_trial_run/backtests/135-02_laggards-rise-in-broad-rises_1d`
Measure: `measure.py`
