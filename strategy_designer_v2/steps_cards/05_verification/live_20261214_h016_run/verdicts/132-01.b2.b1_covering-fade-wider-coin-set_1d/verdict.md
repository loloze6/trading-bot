---
plan: 132-01.b2.b1_covering-fade-wider-coin-set_1d
idea: 132-01.b2.b1_covering-fade-wider-coin-set
fit: exact
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: mean short-direction excess 5-bar move (minus coin's normal 5-day drift): 0.0214443; t, same-day cases taken together: 1.34436 (threshold: confirm: above 0 with t >= 2; reject: t <= -2)
- Supporting check: heavy minus light volume-ratio excess move (Welch t 0.256): 0.00768898, passed: True
- Counts: cases: 51, distinct days: 45
- Decided by: The mean move has |t| < 2 and no reject rule is met: every other result is inconclusive.
- Reading: The sharp rally is recomputed from closes inside each window as the 1-day return over the std of the last 20 daily returns, a bar counting as the situation if either the std including or excluding that day gives >= 2, and active bars too early in a window to compute it are left out of the agreement; cases are short bets (forecast rising in size by >= 2 points from its low since the last bet or flat), the first per 5-bar grid cell of each window, with no extra regime filter; the volume ratio's 20-volume mean includes the case's own bar; the clustered t uses the day-summed deviations with a G/(G-1) correction.
- Size: unusual move +2.14 % (t 1.36, the cases of one day together: 45 days) per case over 5 bars, 0.176 of the coin's usual move (11.73 %); normal drift in its direction -0.85 %, total +1.30 %; 51 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.344 (not below 1), 51 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/132-01.b2.b1_covering-fade-wider-coin-set_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-01.b2.b1_covering-fade-wider-coin-set_1d`
Measure: `measure.py`
