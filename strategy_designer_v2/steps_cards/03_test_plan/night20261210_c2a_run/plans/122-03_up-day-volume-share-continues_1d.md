---
idea: 122-03_up-day-volume-share-continues
brief: 122_rising-market-volume-confirmed-rise-continues
data-instruments: LTC, ALGO, ZEC, AAVE, FIL, DOGE, BCH, XMR, ATOM, TRX, ETH, LDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: share of the last 10 days' volume traded on up days, in a rising market -> kept: `UpDayVolumeShareComponent` (10 bars, share of the window's volume); the rising market is the header's regime, added by code.
- Comparison: up-day volume set against all volume of the same 10 days -> kept: the share is that ratio; the larger it is, the larger the position.
- Outcome: a larger rise over the next 5 days -> kept: the book holds each bet 5 daily bars, long only.
- Verdict transfer: yes: the test grades the position by the same up-day share inside the rising regime, then asks whether larger shares are followed by larger 5-day rises.
Forecast: The forecast uses one component, the share of the last 10 daily bars' volume that traded on bars closing above the prior close (`UpDayVolumeShareComponent`, period 10, form "share"). This share runs from 0 to 1 and is standardised against its own 60 past values, so a usual share gives about +10. The forecast is that value. It is never negative, which keeps the book long only. It is 0 only when no up-day volume occurred, and it grows in proportion to the share, up to the cap of 20. The rising-trend regime is added by code, so the book is flat outside it.
Config: 122-03_up-day-volume-share-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the bars with a non-zero forecast, taken on a non-overlapping 5-bar grid within each window. For each one, take the coin's 5-bar forward return minus that coin's mean 5-bar return over all its windows. Regress this excess return on the bar's forecast (`up_vol_share` post_pipeline_value) and read the slope's t.
- Supporting check: On the same cases, the mean excess return of the top third of forecasts minus that of the bottom third must be above 0.
- Confirm: The slope is positive with t ≥ 2, and the top-minus-bottom-third difference is above 0.
- Reject: The slope is negative with t ≤ -2. This would mean that higher up-day volume shares are followed by smaller 5-day rises than usual.
- Inconclusive: Any slope with |t| < 2 is inconclusive. A positive slope with t ≥ 2 whose top-minus-bottom-third difference is not above 0 is also inconclusive. The test needs at least 100 independent grid cases across all coins and windows, or it is inconclusive whatever the t.
