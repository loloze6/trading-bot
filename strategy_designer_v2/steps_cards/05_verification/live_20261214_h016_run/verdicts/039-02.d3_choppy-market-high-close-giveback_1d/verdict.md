---
plan: 039-02.d3_choppy-market-high-close-giveback_1d
idea: 039-02.d3_choppy-market-high-close-giveback
fit: adapted
status: inconclusive
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (1724 of 1724; 90 % needed).
Evidence:
- Main measure: pooled OLS slope of next-day excess return on forecast (regime bars, non-zero forecast): 0.000240342; t with day-clustered standard errors: 1.71178 (threshold: confirm: slope > 0 with t >= 2 and supporting check passes; reject: slope < 0 with t <= -2)
- Supporting check: mean next-day excess return on bars with forecast <= -5: -0.00184595, passed: True
- Counts: distinct regime days with a non-zero forecast: 1043, regime bars with a non-zero forecast (with next-day return): 1713, bars with forecast <= -5: 685
- Decided by: The slope's |t| is below 2.
- Reading: Situation side taken as short when the raw close location (last_history_value, recomputed from high/low/close where missing) is above mid-range and long below; regime bars are regime_trend == 'choppy' and regime_agitation == 'agitated'; the slope is OLS with an intercept and day-clustered (CR1) standard errors; the coin's mean daily return pools every bar of all its windows; the plan's minimum of 100 distinct regime days is applied as 'not observable'.
- Size: unusual move +0.38 % (t 2.09, the cases of one day together: 801 days) per case over 1 bars, 0.074 of the coin's usual move (5.20 %); normal drift in its direction -0.00 %, total +0.38 %; 1188 cases
- Effect check (common/verdicts.md): unclear: t in the idea's direction +1.712 (not below 1), 685 cases (30 needed)
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/039-02.d3_choppy-market-high-close-giveback_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/039-02.d3_choppy-market-high-close-giveback_1d`
Measure: `measure.py`
