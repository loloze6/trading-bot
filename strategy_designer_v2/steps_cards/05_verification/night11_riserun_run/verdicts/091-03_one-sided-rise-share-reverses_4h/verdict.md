---
plan: 091-03_one-sided-rise-share-reverses_4h
idea: 091-03_one-sided-rise-share-reverses
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean short-direction 18-bar excess return over coin mean (forecast < 0 grid cases): 0.000107361; t of the mean, cases of one day summed together: 0.0275982 (threshold: confirm: mean > 0 with day-clustered t >= 2 and corr > 0; reject: t <= -2; fewer than 100 cases: not observable)
- Supporting check: correlation of |forecast| with short-direction excess return: 0.023582, passed: True
- Counts: cases: 1212, days: 448
- Decided by: t between -2 and 2 (inconclusive rule). No effect (common/verdicts.md): t in the idea's direction +0.028 (below 1), 1212 cases (30 needed).
- Reading: Cases are grid bars 0, 18, 36, ... of each window with forecast < 0 and a full 18-bar forward return in the window, the coin's mean is the mean of its non-overlapping 18-bar grid returns over all its windows, days are UTC dates of the case bar (clustered t with G/(G-1) correction), and the falling profile is read from the recorded regime ('unknown' = not vetoed to chop).
- Size: unusual move +0.67 % (t 2.63, the cases of one day together: 1184 days) per case over 18 bars, 0.067 of the coin's usual move (9.40 %); normal drift in its direction -0.74 %, total -0.07 %; 2770 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.028 (below 1), 1212 cases (30 needed)
Plan: `steps_cards/03_test_plan/night11_riserun_run/plans/091-03_one-sided-rise-share-reverses_4h.md`
Record: `steps_cards/04_backtest/night11_riserun_run/backtests/091-03_one-sided-rise-share-reverses_4h`
Measure: `measure.py`
