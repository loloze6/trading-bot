---
plan: 133-02_close-pinned-near-fall-low_1d
idea: 133-02_close-pinned-near-fall-low
fit: adapted
status: not observable
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in rising agitated (29 of 29; 90 % needed).
Evidence:
- Main measure: mean short-signed drift-adjusted 5-bar return per signal: -0.0625866 (threshold: confirm: t >= 2 with check passing; reject: t <= -2; fewer than 30 cases is not decidable)
- Supporting check: none
- Counts: cases: 19, days: 16
- Decided by: Only 19 cases across all coins and windows, fewer than the plan's minimum of 30.
- Reading: The fall is recomputed from closes as the 3-day simple return ending 3 bars ago over the 20-bar std (ddof 1) of one-bar returns times sqrt(3), the std taken either at the bar or 3 bars back, and active bars too early in a window to compute it are left out of the agreement; a case is a forecast bet (rise of at least 2 points on its side), first per 5-bar grid cell from each window's first row, its return signed by the forecast's side; the day-clustered t sums deviations per UTC day with a G/(G-1) correction; the supporting check compares the unsigned drift-adjusted return of the top floor(n/2) cases by |forecast| with the bottom floor(n/2); fewer than 30 cases gives 'not observable'.
- Size: unusual move -6.26 % (t -2.48, the cases of one day together: 16 days) per case over 5 bars, -0.552 of the coin's usual move (11.92 %); normal drift in its direction -0.35 %, total -6.61 %; 19 cases
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/133-02_close-pinned-near-fall-low_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/133-02_close-pinned-near-fall-low_1d`
Measure: `measure.py`
