---
plan: 134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d
idea: 134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in calm (171 of 171; 90 % needed).
Evidence:
- Main measure: mean excess short 20-bar return per case: 0.0464482; t of the mean, cases of a day summed: 2.03449 (threshold: confirm: mean > 0 with t >= 2 (cases of a day summed); reject: t <= -2)
- Supporting check: OLS slope of excess 20-bar return on fall depth (raw usual moves) (slope=0.070409): 1.87542, passed: False
- Counts: cases: 122, distinct days: 68
- Decided by: Inconclusive: the main measure meets the confirm rule but the slope's |t| < 2.
- Reading: A case is the first short bet (forecast at least 2 points deeper than its lowest short level since the last bet) in each 20-bar grid cell counted from each window's first row, kept only if close[t+20] is in the same window, with no extra regime filter; the main t sums deviations per UTC day; the slope is ordinary OLS of the un-negated excess return on the recorded raw value (recomputed from prices if missing), a positive slope meaning a deeper fall gives a lower return; the plan's 30 cases on 30 days minimum is applied as 'not observable'.
- Size: unusual move +4.64 % (t 2.05, the cases of one day together: 68 days) per case over 20 bars, 0.183 of the coin's usual move (23.80 %); normal drift in its direction -1.66 %, total +2.98 %; 122 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +2.034 (not below 1), 122 cases (30 needed)
Plan: `steps_cards/03_test_plan/v8coins_direction_run/plans/134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d.md`
Record: `steps_cards/04_backtest/v8coins_direction_run/backtests/134-01.g1.b1.g1.d1.d2.b2.b1_sharper-unbounced-fall-more-coins_1d`
Measure: `measure.py`
