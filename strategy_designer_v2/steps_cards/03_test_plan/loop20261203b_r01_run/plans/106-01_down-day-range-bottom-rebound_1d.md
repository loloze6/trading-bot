---
idea: 106-01_down-day-range-bottom-rebound
brief: 106_choppy-agitated-down-day-range-floor-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: d47f1db0e1e9
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day, in a choppy, agitated market, with the close low in the 20-day high-to-low range -> adapted: the down day is a regime veto (no position on up or flat days); the close's place in the 20-day range is graded, and only the lower half carries a long position.
- Comparison: the lower the close in the range, the larger the rise -> kept: the forecast grows as the close nears the 20-day low, so lower closes are compared with higher ones through position size.
- Outcome: the price rises over the next 3 days -> kept: the book holds each bet for 3 daily bars, long only.
- Verdict transfer: yes: the test measures the idea's own range position, on down days only, inside its regime, over its 3-day horizon.
Forecast: On a down day (today's close below yesterday's), the forecast reads where the close sits in its 20-day high-to-low range, using `DonchianBreakoutComponent` (period 20, highs and lows, today included). It is standardised over its past 60 values, negated and clipped at 0. The forecast is 0 at or above the middle of the range. Below the middle it is positive and grows steadily as the close nears the 20-day low, reaching about +10 to +20 at the floor. On up or flat days a veto sends the bar to a flat regime, so the forecast is 0. The choppy agitated regime is added by code, and the book is flat outside it. The forecast is never negative.
Config: 106-01_down-day-range-bottom-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The slope of the coin's 3-bar forward return on the forecast. The return is the move from the bar's close, minus the coin's mean 3-bar return over all windows (holding). It is measured on bars with forecast > 0, on the non-overlapping 3-bar grid of each window. Its t is computed with cases on the same day summed together.
- Supporting check: The mean of that excess 3-bar return over the same cases is above 0.
- Confirm: The slope's t is at least +2 and the mean excess return over the cases is positive.
- Reject: The slope's t is -2 or less, meaning lower closes in the range are followed by smaller rises or further falls.
- Inconclusive: A slope t between -2 and +2 is inconclusive. A t of +2 or more with a mean excess return at or below 0 is also inconclusive. So is any result from fewer than 100 cases on the grid across all coins and windows.
