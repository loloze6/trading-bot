---
plan: 133-08.g1_choppy-weekly-lead-given-back_1d
idea: 133-08.g1_choppy-weekly-lead-given-back
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy (6325 of 6325; 90 % needed).
Evidence:
- Main measure: mean of (forecast/10) x (coin 7-bar return minus other coins' mean 7-bar return), grid bars, before costs: 0.00783613; t of the mean, cases of one day summed into one deviation: 1.65171 (threshold: confirm: mean > 0 with t >= 2; reject: mean < 0 with t <= -2; over >= 100 cases on >= 30 distinct days)
- Supporting check: book Sharpe minus holding Sharpe on choppy coin-days, before costs: -0.124704, passed: False
- Counts: cases: 880, distinct days: 330
- Decided by: The t lies between -2 and 2, which the plan calls inconclusive.
- Reading: Cases are the grid bars 0,7,14,... of each window with a non-zero forecast and a bar 7 rows later in the same window, the peers' mean uses the other coins with both closes present, the day-clustered t uses a G/(G-1) correction, and the supporting check's book is position after the close x the next close-to-close return on coin-days with regime_trend 'choppy', averaged over coins per day.
- Size: unusual move +0.44 % (t 1.02, the cases of one day together: 701 days) per case over 7 bars, 0.037 of the coin's usual move (14.49 %); normal drift in its direction -0.04 %, total +0.40 %; 970 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.652 (not below 1), 880 cases (30 needed)
Plan: `steps_cards/03_test_plan/n1218_strongweak_run/plans/133-08.g1_choppy-weekly-lead-given-back_1d.md`
Record: `steps_cards/04_backtest/n1218_strongweak_run/backtests/133-08.g1_choppy-weekly-lead-given-back_1d`
Measure: `measure.py`
