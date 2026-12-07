---
idea: 110-01_lower-shadow-rebound-graded
brief: 110_falling-agitated-lower-wick-rebound
data-instruments: LTC, AVAX, ZEC, LDO, GRT, DOGE, ALGO, AAVE, ADA, CRV, BTC, XRP
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 3583d10e2266
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day's lower shadow, against the coin's average daily high-low range over the past 20 days, in a falling, agitated market -> kept
- Comparison: the longer the shadow, the larger the rise; other days in that market are the baseline -> kept
- Outcome: the coin rises over the next 3 days, more after a longer shadow -> kept
- Verdict transfer: yes: the forecast is the shadow in 20-day mean ranges, held 3 days inside the falling agitated regime, so its gains are the idea's claim.
Forecast: The forecast uses `LowerWickComponent` with `relative_to` "range", `base_period` 20 and `exclude_current` 0. Its raw value is the day's lower shadow, min(open, close) − low, divided by the mean high-low range of the last 20 days. `standardise` (window 60, min_periods 20) divides that by the shadow's own mean size over the prior 60 days, times 10, capped at 20. The forecast is therefore never negative, which keeps the book long only. It is near 0 on a day with no lower shadow and about +10 for a shadow of usual length. It rises continuously up to +20 for a shadow twice its usual length or more. Step 3's code adds the falling agitated regime, so the forecast is 0 on every bar outside it.
Config: 110-01_lower-shadow-rebound-graded_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Use bars in the falling agitated regime (read from `regime_trend` and `regime_agitation`), sampled on a non-overlapping 3-bar grid per window. Regress each coin's 3-bar forward return, minus that coin's mean 3-bar return over all its windows, on the bar's forecast (`post_pipeline_value`). Cases on the same date are averaged into one. The measure is the slope's t.
- Supporting check: On the same cases, the top third of forecasts must have a mean excess 3-bar return above that of the bottom third.
- Confirm: The slope's t is 2 or more, and the top-third minus bottom-third difference is above 0.
- Reject: The slope's t is -2 or less, meaning longer shadows are followed by smaller 3-day returns than the coin's drift.
- Inconclusive: Any slope t between -2 and 2 is inconclusive. A t of 2 or more with a top-minus-bottom difference at or below 0 is also inconclusive. So is any result from fewer than 100 independent dated cases in the regime.
