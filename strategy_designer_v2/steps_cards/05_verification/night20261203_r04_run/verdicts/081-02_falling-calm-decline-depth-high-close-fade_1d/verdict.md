---
plan: 081-02_falling-calm-decline-depth-high-close-fade_1d
idea: 081-02_falling-calm-decline-depth-high-close-fade
fit: exact
status: no effect
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in falling calm (2277 of 2277; 90 % needed).
Evidence:
- Main measure: mean next-bar short-direction return minus the coin's mean daily return, over cases: -0.000124156; t (cases of one day summed): -0.095448 (threshold: confirm: mean > 0 with day-clustered t >= 2 over >= 100 case-days and check difference > 0; reject: mean < 0 with t <= -2, or check Welch t <= -2)
- Supporting check: deeper minus shallower half mean short excess return (Welch t = 0.828): 0.00130876, passed: True
- Counts: case-days: 934, cases: 2274, deeper half cases: 1137, shallower half cases: 1137
- Decided by: Inconclusive: the main t is between -2 and 2. No effect (common/verdicts.md): t in the idea's direction -0.095 (below 1), 934 cases (30 needed).
- Reading: Close location = (close - low)/(high - low); cases are bars with forecast < 0 on the 1-bar grid (every bar) with a next close in the same window; the coin's mean daily return is the mean of all its 1-bar returns over all windows; the day-clustered t uses per-day summed deviations with a D/(D-1) correction; the median split puts |forecast| > median in the deeper half and <= median in the shallower half; the 100 case-day minimum is applied as 'not observable'.
- Size: unusual move +0.01 % (t 0.05, the cases of one day together: 618 days) per case over 1 bars, -0.001 of the coin's usual move (4.73 %); normal drift in its direction -0.06 %, total -0.05 %; 1238 cases
- Effect check (common/verdicts.md): no effect: t in the idea's direction -0.095 (below 1), 934 cases (30 needed)
Plan: `steps_cards/03_test_plan/night20261203_r04_run/plans/081-02_falling-calm-decline-depth-high-close-fade_1d.md`
Record: `steps_cards/04_backtest/night20261203_r04_run/backtests/081-02_falling-calm-decline-depth-high-close-fade_1d`
Measure: `measure.py`
