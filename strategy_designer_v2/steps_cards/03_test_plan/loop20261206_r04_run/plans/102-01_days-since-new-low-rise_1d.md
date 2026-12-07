---
idea: 102-01_days-since-new-low-rise
brief: 102_falling-agitated-held-low-time-rises
data-instruments: XRP, ALGO, ZEC, INJ, GRT, DOGE, XMR, BCH, DOT, TRX, ADA, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, agitated market, with days passing since the coin's low last set a new 30-day low -> adapted: the regime is the condition, and inside it the position is graded by the days since the 30-day low, which saturates after 29 days.
- Comparison: none -> kept
- Outcome: the price rises over the next 5 days, more after longer stretches -> kept: a long position held for 5 bars that grows with the days since the low.
- Verdict transfer: yes: the test measures whether the 5-day gain grows with the days since the last 30-day low, inside the idea's own regime.
Forecast: Inside the falling agitated regime (added by code), the forecast is built from `BarsSinceLowComponent` (period 30, max_bars 30, source "low"). Its raw value is 30 minus the days since the lowest low of the last 30 bars, which is the last new 30-day low. That value is standardised over 60 bars (min_periods 20), giving x' from 0 to 20. A standardised constant (+10) gets weight 2 and x' gets weight -1, so the forecast is 20 - x'. It is near 0 just after a fresh low and grows steadily as the days without a new low add up, reaching its largest values when the low is about 29 days old. Since x' is capped at 20 and never negative, the forecast stays between 0 and 20 (long only). It is 0 outside the regime.
Config: 102-01_days-since-new-low-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: On bars where regime_trend is falling and regime_agitation is agitated, take the non-overlapping 5-bar grid of each window. For each case, compute the coin's 5-bar return minus that coin's mean 5-bar return over all windows. The measure is the least-squares slope of this excess return on the forecast, with its t over all coins' cases together.
- Supporting check: On the same cases, the mean excess 5-bar return of the cases with the top third of forecasts, minus that of the bottom third (Welch), must be above 0.
- Confirm: The slope's t is 2 or more, and the top-minus-bottom-third difference is positive.
- Reject: The slope's t is -2 or less, meaning longer stretches without a new low are followed by lower excess returns.
- Inconclusive: A slope t between -2 and 2, or t of 2 or more with a top-minus-bottom difference that is not positive. Fewer than 150 grid cases in the regime, or cases on fewer than 60 distinct days, is inconclusive whatever the t.
