---
plan: 132-02.g1_heavy-volume-rally-next-day-fade_1d
idea: 132-02.g1_heavy-volume-rally-next-day-fade
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (56 of 56; 90 % needed).
Evidence:
- Main measure: mean next-day short return in excess of the short of the coin's mean daily return: 0.0191308; t of the mean, cases summed per day: 1.81609 (threshold: confirm: mean > 0 with t >= 2 and heavy minus light > 0; reject: t <= -2 or heavy-minus-light Welch t <= -2)
- Supporting check: heavy minus light mean excess short return (Welch t 1.334): 0.0213085, passed: True
- Counts: case days: 50, cases: 56, heavy cases: 26, light cases: 26
- Decided by: The main t is between -2 and 2 (or not measurable).
- Reading: Spike recomputed in-window as the day's close-to-close return over the 20-day std of daily returns (accepted if >= 2 under ddof 1, ddof 0 or the previous 20 returns; on a window's first 20 bars, where it cannot be computed, the recorded heavy_rally raw value > 0 under regime mean_reversion stands in); the main mean is over cases with a t whose standard error clusters (sums) case deviations per UTC day; the minimum of 30 case days is treated as a minimum count (not observable); the median split puts ratio above the median in heavy, at or below in light, on case rows with a 20-bar volume ratio, and its Welch t uses case rows; a reject rule is checked before the confirm rule.
- Size: unusual move +1.91 % (t 1.83, the cases of one day together: 50 days) per case over 1 bars, 0.372 of the coin's usual move (5.20 %); normal drift in its direction -0.16 %, total +1.75 %; 56 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.816 (not below 1), 26 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/132-02.g1_heavy-volume-rally-next-day-fade_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/132-02.g1_heavy-volume-rally-next-day-fade_1d`
Measure: `measure.py`
