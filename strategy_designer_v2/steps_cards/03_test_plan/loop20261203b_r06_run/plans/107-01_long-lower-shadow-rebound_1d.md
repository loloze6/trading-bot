---
idea: 107-01_long-lower-shadow-rebound
brief: 107_rising-agitated-lower-wick-rebound
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, TRX, ADA, XRP, ZEC, INJ, AAVE
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, agitated market, a day's lower shadow against the coin's average daily range over the past 20 days -> kept: the regime is added by code, and `LowerWickComponent` ("range", `base_period` 20) measures the shadow over the 20-day mean range.
- Comparison: longer shadows against shorter ones and ordinary days of the same market -> kept: the forward return is compared across forecast sizes, on the regime's bars only.
- Outcome: a larger rise over the next 3 days -> kept: 3 bars on daily bars.
- Verdict transfer: yes: the forecast is exactly the idea's graded shadow size inside its regime, held for its 3-day horizon.
Forecast: Inside the rising-agitated regime, the forecast is the day's lower shadow (from the lower of open and close down to the low) divided by the mean high-low range of the last 20 days, bar t included. It is standardised against its own past 60 values (target 10, cap 20). The forecast is 0 on a day with no lower shadow and grows linearly with the shadow's length, to about +10 for a usual shadow and +20 for a shadow twice its usual size or more. It is never negative, so the book is long only, and it is flat outside the regime.
Config: 107-01_long-lower-shadow-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The sample is the bars in the regime (`regime_trend` rising and `regime_agitation` agitated) on a non-overlapping 3-bar grid of each window. On each, regress the coin's 3-day forward return, minus its mean 3-day return over all windows (holding the coin), on the bar's forecast. Read the slope's t with the cases of one day taken together.
- Supporting check: The mean excess 3-day return of the cases in the top third of forecast must be above 0 (shadows of this size rise more than holding).
- Confirm: The slope's t is 2 or more and the top-third mean excess return is above 0.
- Reject: The slope's t is -2 or less: longer shadows bring a smaller rise, or further falls.
- Inconclusive: A slope t between -2 and 2, or a t of 2 or more with a top-third mean at or below 0. Fewer than 100 grid cases in the regime, over all coins and windows, is also inconclusive.
