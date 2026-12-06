---
idea: 107-02_shadow-share-of-range-rise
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
- Situation: a day's lower shadow fills a large share of its high-to-low range, in a rising, agitated market -> kept: the lower shadow over the day's range, inside the brief's regime.
- Comparison: larger shadow share against smaller shadow share, within the same market -> kept: the forecast grows with the share, and the comparison is across days of different share inside the regime.
- Outcome: a larger rise over the next 3 days -> kept: a long position held 3 bars, its size growing with the share.
- Verdict transfer: yes: the forecast is the idea's own measure, graded on the idea's own horizon, so a confirm or reject of the share-to-rise relation transfers.
Forecast: The forecast uses one indicator, `LowerWickComponent` with `relative_to` "range". It is (min(open, close) − low) / (high − low) of the day, from 0 to 1. It is 0 when the day has no lower shadow and 1 when the shadow spans the whole range. The value is standardised against its own last 60 values, so an average shadow share gives about +10, capped at +20. The forecast is never negative, so the strategy is long only. It is near 0 on days without a lower shadow and grows linearly with the shadow's share of the range. Code adds the rising-agitated regime, and the book is flat outside it.
Config: 107-02_shadow-share-of-range-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The cases are the bars in the regime with a recorded forecast, on the non-overlapping 3-bar grid of each window. For each case, take the coin's 3-bar forward return minus the coin's mean 3-bar return over all windows (holding the coin). Regress this excess return on the forecast and read the t of the slope.
- Supporting check: Split the cases into thirds by forecast. The mean excess 3-bar return of the top third minus that of the bottom third must be above 0.
- Confirm: The slope's t is 2 or more and the top-third minus bottom-third difference is above 0.
- Reject: The slope's t is −2 or less, meaning a larger shadow share brings a smaller rise.
- Inconclusive: Any slope t between −2 and 2 is inconclusive. A slope t of 2 or more with a top-minus-bottom difference at or below 0 is also inconclusive. At least 100 grid cases in the regime, across all coins, are required; with fewer, the result is inconclusive.
