---
plan: 039-02.d3.b1.b1.b1_high-close-giveback-more-coins_1d
idea: 039-02.d3.b1.b1.b1_high-close-giveback-more-coins
fit: exact
status: confirmed
---
Situation check: 100 % of the active bars match the plan's situation and side
Regime check (code, the record's columns): 100 % of the active bars are in choppy agitated (884 of 884; 90 % needed).
Evidence:
- Main measure: OLS slope of next-day excess return on forecast (bars in regime, forecast < 0): 0.000653476; OLS slope t: 2.20005 (threshold: confirm: slope t >= 2 with supporting check passed and >= 100 cases; reject: slope t <= -2 with >= 100 cases)
- Supporting check: mean timing gain: position x (next-day return - coin mean daily return) > 0: 0.000853522, passed: True
- Counts: cases in the regime with a nonzero forecast: 881
- Decided by: Slope t 2.20 >= 2, mean timing gain above 0, and 881 >= 100 cases: the confirm rule.
- Reading: Situation bars are those whose raw component value (close above mid-range, recomputed from prices where not recorded) is > 0 with a short forecast; cases are pooled over all coins and windows, one per bar in regime_trend 'choppy' and regime_agitation 'agitated' with forecast < 0 and a next close in the same window; each coin's mean daily return is over all its 1-bar returns in all windows; the slope t is the ordinary OLS t; a count below 100 is reported as 'not observable'.
- Size: unusual move +0.40 % (t 1.51, the cases of one day together: 410 days) per case over 1 bars, 0.076 of the coin's usual move (5.20 %); normal drift in its direction -0.15 %, total +0.25 %; 574 cases
- Direction check on the check half (2022 onward) (the years step 7 does not explore): agrees: main measure +0.0003928 on the check half (2022 onward) against +0.0006535 on every window
Plan: `steps_cards/03_test_plan/live_20261214_h016_run/plans/039-02.d3.b1.b1.b1_high-close-giveback-more-coins_1d.md`
Record: `steps_cards/04_backtest/live_20261214_h016_run/backtests/039-02.d3.b1.b1.b1_high-close-giveback-more-coins_1d`
Measure: `measure.py`
