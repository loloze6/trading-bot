---
plan: 133-06.c3_high-funding-rally-persists_1d
idea: 133-06.c3_high-funding-rally-persists
fit: adapted
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Evidence:
- Main measure: mean unusual 5-day move after a long bet (return minus coin's normal 5-day drift): 0.0353482; t of the mean, cases summed per day: 2.56884 (threshold: confirm: mean > 0 with t >= 2 and supporting check passes; reject: mean < 0 with t <= -2)
- Supporting check: Spearman(forecast at signal bar, unusual 5-day move) > 0: 0.102083, passed: True
- Counts: distinct case days: 136, cases: 229, active bars checked: 378
- Decided by: The mean unusual 5-day move is above 0 with t >= 2 and the Spearman correlation is above 0 (confirm rule).
- Reading: The situation is checked as a positive 1-day close-to-close move and funding above the mean of up to 90 prior bars of the same window (the 2-sd size of the gap is not rechecked because the gap's history before each window is not recorded), with a positive forecast; a case is the first long bet (forecast rise of >= 2 points from its lowest level since the last bet, from 0 after a flat) in each 5-bar grid cell from each window's first row; the t clusters deviations by calendar day; the plan's 'fewer than 30 distinct case days' minimum is reported as 'not observable'.
- Size: unusual move +3.53 % (t 2.58, the cases of one day together: 136 days) per case over 5 bars, 0.288 of the coin's usual move (11.82 %); normal drift in its direction +0.54 %, total +4.08 %; 229 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0274 on the check half (2022 onward) against +0.03535 on every window
Plan: `steps_cards/03_test_plan/n1217_funding_run/plans/133-06.c3_high-funding-rally-persists_1d.md`
Record: `steps_cards/04_backtest/n1217_funding_run/backtests/133-06.c3_high-funding-rally-persists_1d`
Measure: `measure.py`
