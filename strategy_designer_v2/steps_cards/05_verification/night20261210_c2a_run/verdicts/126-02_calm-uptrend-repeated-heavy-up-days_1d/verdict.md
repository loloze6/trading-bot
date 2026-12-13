---
plan: 126-02_calm-uptrend-repeated-heavy-up-days_1d
idea: 126-02_calm-uptrend-repeated-heavy-up-days
fit: adapted
status: mismatch
---
Situation check: 28 % of the active bars are bars of the plan's situation on its side (90 % needed).
Regime check (code, the record's columns): 100 % of the active bars are in rising calm (2998 of 2998; 90 % needed).
- Decided by: Fewer than 90% of the bars with a non-zero forecast are bars where the up-day volume is above its usual level with a long forecast: the config's forecast does not follow the plan's situation.
- Reading: Situation = standardised raw upvol (raw x10 / mean |raw| of past 60 in-window values, min 20) above 10, raw from last_history_value or recomputed from prices where missing; in regime = regime_trend 'rising' and regime_agitation 'calm'; the coin's mean 5-bar return is taken over all its windows' grid bars; a supporting check with an empty group counts as failed.
Plan: `steps_cards/03_test_plan/night20261210_c2a_run/plans/126-02_calm-uptrend-repeated-heavy-up-days_1d.md`
Record: `steps_cards/04_backtest/night20261210_c2a_run/backtests/126-02_calm-uptrend-repeated-heavy-up-days_1d`
Measure: `measure.py`
