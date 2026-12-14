---
idea: 122-02_bounce-sold-weekly-fall
brief: 122_falling-agitated-decline-spreads-over-week
data-instruments: BTC, NEAR, XMR, CRV, GRT, DOGE, AAVE, AVAX, ZEC, ATOM, INJ, ADA
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's rise over its last 3 days, in a falling, agitated market -> kept: the 3-day percent return, with the regime added by code
- Comparison: the larger the rise, the larger the fall that follows -> kept: the short position grows with the size of the 3-day rise
- Outcome: the coin falls over the next 7 days -> kept: 7-bar forward return, judged short against the coin's normal drift
- Verdict transfer: yes: the test bets short in proportion to the 3-day rise inside the regime and judges the 7-day fall that follows.
Forecast: The forecast is the coin's 3-day percent return, scaled by `standardise` against its own last 60 values (about 10 for a usual-sized move), then negated. It is then clipped at 0 from above, so it is never long. After a 3-day rise the forecast is negative, a short that grows with the size of the rise, up to -20. After a flat or falling 3 days it is zero. The book holds nothing outside falling agitated bars, because step 3's code adds that regime.
Config: 122-02_bounce-sold-weekly-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 7 bars
- Main measure: The cases are bars on each window's non-overlapping 7-bar grid where the forecast is below 0, inside the regime. On those cases, regress the coin's 7-bar forward return minus its normal 7-bar drift on the size of the short, |forecast|. The drift is the coin's mean 7-bar return over all windows. Report the slope's t.
- Supporting check: On the same cases, the |forecast|-weighted mean of the short-side excess return, -(forward return - drift), is above 0.
- Confirm: The slope is negative with t ≤ -2, and the supporting check is above 0.
- Reject: The slope is positive with t ≥ +2, meaning larger rises are followed by smaller falls or by rises.
- Inconclusive: Any slope t between -2 and +2 is inconclusive. A slope with t ≤ -2 whose supporting check fails is also inconclusive. The test needs at least 50 grid cases across coins.
