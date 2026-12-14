---
idea: 124-01_worst-day-share-rebound
brief: 124_concentrated-fall-burst-rebound
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 783ef515fd2a
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: falling agitated market, close down over the last 10 days, graded by the worst session's share of the fall -> kept: the regime is added by code, and `TopLossesShareOfFallComponent` (period 10, k 1, "share") is 0 unless the 10-day close fell, then equals the largest one-day loss over the net fall.
- Comparison: a larger share of the fall in one session against a smaller share -> kept: the forecast grows with the share, so cases are compared across its size.
- Outcome: the coin rises over the next 5 days, more as the share grows -> kept: a long position held 5 bars.
- Verdict transfer: yes: the config measures the idea's share, gate and horizon as stated, so a confirm or reject on it is a confirm or reject of the idea.
Forecast: One component, `TopLossesShareOfFallComponent` with period 10, k 1 and form "share". When the close is not below its value 10 days ago, it is 0 and the book is flat. When the close has fallen over 10 days, it is the largest single-day loss in that window divided by the net 10-day fall. It is standardised against its own past 60 values (target 10, cap 20). The forecast is never negative, so the book is long only. The position is larger the more of the fall sits in one session. Outside the falling, agitated regime that the code adds, the forecast is 0.
Config: 124-01_worst-day-share-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is the non-overlapping 5-bar grid of each window, keeping grid bars in the falling, agitated regime with a forecast above 0. On it, take the OLS slope of the coin's 5-bar forward return minus that coin's mean 5-bar return over all windows (holding) against the forecast, and read the slope's t.
- Supporting check: On the same cases, the forecast-weighted mean of the 5-bar excess return over holding is above 0.
- Confirm: The slope's t is 2 or more and the forecast-weighted mean excess return is above 0, on at least 100 independent cases.
- Reject: The slope's t is -2 or less, on at least 100 independent cases.
- Inconclusive: A slope t between -2 and 2, or a confirming slope with a weighted excess return at or below 0, or fewer than 100 independent cases.
