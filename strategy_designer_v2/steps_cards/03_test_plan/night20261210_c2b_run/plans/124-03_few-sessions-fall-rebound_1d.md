---
idea: 124-03_few-sessions-fall-rebound
brief: 124_concentrated-fall-burst-rebound
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 783ef515fd2a
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: falling agitated market, close down over the last 10 days, few largest drops making half the fall -> adapted: within a 10-day net fall, "days needed to reach half" made graded as the share of the net fall carried by the two largest daily drops (the brief's "largest session or two"); zero when the 10 days did not fall.
- Comparison: concentrated falls against equally deep gradual falls, and against ordinary days in the same market -> kept
- Outcome: the coin rises over the next 5 days, more the more concentrated the fall -> kept
- Verdict transfer: yes: a top-2 share of at least half is exactly "two days or fewer reach half", and a larger share means fewer days, so a result on the graded share confirms or rejects the idea's ordering of falls.
Forecast: The forecast is the share of the coin's 10-day net price fall carried by its two largest daily drops, using TopLossesShareOfFallComponent with period 10, k 2 and form "share". The share is standardised against its own last 60 values. It is 0 when the last 10 days did not fall, so the book is flat then. On a fall it is positive and grows as more of the fall sits in the two biggest sessions, which means fewer days are needed to reach half the fall. It is never negative, so the strategy is long only. Step 3's code confines it to the falling agitated regime.
Config: 124-03_few-sessions-fall-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The sample is non-overlapping 5-bar grid points in each window where the bar is in the regime and the forecast is above 0. For each, take the coin's 5-day return minus the coin's mean 5-day return over all windows. Regress that excess return on the forecast and read the t of the slope.
- Supporting check: On the same grid, compare the cases in the top third of the forecast with all regime grid points, whatever their forecast. The top third's mean excess 5-day return minus the all-points mean must be above 0. This is the "ordinary days in the same market" test.
- Confirm: Both must hold: a slope t of +2 or more, and the supporting check passes.
- Reject: A slope t of -2 or less: more concentrated falls are followed by smaller 5-day returns.
- Inconclusive: Any slope t between -2 and +2 is inconclusive. So is a positive slope t of 2 or more when the top third does not beat the regime's mean. Fewer than 60 grid cases with a forecast above 0 is inconclusive whatever the t.
