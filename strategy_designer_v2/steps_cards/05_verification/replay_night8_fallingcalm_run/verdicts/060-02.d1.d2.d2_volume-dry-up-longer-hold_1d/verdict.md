---
plan: 060-02.d1.d2.d2_volume-dry-up-longer-hold_1d
idea: 060-02.d1.d2.d2_volume-dry-up-longer-hold
fit: adapted
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling (2195 of 2195; 90 % needed).
Evidence:
- Main measure: mean of forecast/10 x (20-bar forward return minus coin's mean 20-bar return) on grid cases: 0.0075483; t of the mean, cases of one day pooled: 0.179182 (threshold: mean > 0 with t >= 2 (confirm) or mean < 0 with t <= -2 (reject), from at least 30 cases)
- Supporting check: none
- Counts: grid cases with a non-zero forecast: 109, days of the cases: 45, active bars: 2195
- Decided by: Inconclusive: t lies between -2 and 2 (or the sign of the mean disagrees with t's threshold), from at least 30 cases. No effect (common/verdicts.md): t in the idea's direction +0.179 (below 1), 45 cases (30 needed).
- Reading: Situation is ret20 = close[t]/close[t-20]-1 < -10% within the window (falling back to the detector's 'mean_reversion' slot where the 20 bars back are in the unrecorded warm-up) and the expected side is the sign of the raw volume log ratio; grid cases are positions 0,20,40,... of each window with a non-zero forecast and a forward close inside the window; the coin's mean 20-bar return is the mean over the same grid of all its windows; t is the mean over its day-clustered standard error (deviations summed per day, with a D/(D-1) correction); fewer than 30 cases is 'not observable'.
- Size: unusual move +0.96 % (t 0.51, the cases of one day together: 162 days) per case over 20 bars, 0.048 of the coin's usual move (21.24 %); normal drift in its direction -0.45 %, total +0.51 %; 219 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction +0.179 (below 1), 45 cases (30 needed)
Plan: `steps_cards/03_test_plan/replay_night8_fallingcalm_run/plans/060-02.d1.d2.d2_volume-dry-up-longer-hold_1d.md`
Record: `steps_cards/04_backtest/replay_night8_fallingcalm_run/backtests/060-02.d1.d2.d2_volume-dry-up-longer-hold_1d`
Measure: `measure.py`
