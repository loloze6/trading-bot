---
idea: 107-03_shadow-trend-resumption-ten-days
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
- Situation: in a rising, agitated market, a day's lower shadow against its average daily range over the past 20 days -> kept
- Comparison: the longer the shadow, the larger the rise -> kept
- Outcome: the coin rises over the next 10 days -> kept
- Verdict transfer: yes: the forecast is the shadow in 20-day mean ranges, held 10 days inside the named regime, so a slope of 10-day return on it confirms or rejects the idea itself.
Forecast: The forecast is the day's lower shadow, min(open, close) minus low, divided by the mean daily high-low range of the last 20 days, today included (LowerWickComponent, relative_to "range", base_period 20). It is standardised against its own last 60 values, so a usual shadow gives about +10, and it is capped at +20. It is never negative, so the strategy is long only. It is near 0 when the day has no lower shadow and grows in proportion to the shadow's length. The regime code keeps the book flat outside rising agitated days.
Config: 107-03_shadow-trend-resumption-ten-days_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The cases are the in-regime bars on the non-overlapping 10-bar grid of each window. For each case, take the coin's 10-bar return from that close minus the coin's mean 10-bar return over all its windows (holding the coin). Regress this excess return, pooled across coins, on the case's lower_wick post_pipeline_value and read the t of the slope.
- Supporting check: The mean excess 10-bar return of the top third of cases by lower_wick value, minus the mean of all in-regime cases, must be above 0.
- Confirm: The slope's t is 2 or more and the supporting check is positive, with at least 100 cases.
- Reject: The slope's t is -2 or less, with at least 100 cases.
- Inconclusive: A slope t between -2 and 2, a positive t of 2 or more with the check failing, or fewer than 100 in-regime grid cases.
