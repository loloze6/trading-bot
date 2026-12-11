---
idea: 122-03_fall-speed-rebound
brief: 122_young-sharp-fall-rebound-only
data-instruments: LTC, ALGO, XMR, CRV, GRT, DOGE, LDO, DOT, ATOM, TRX, ETH, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 783ef515fd2a
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's current leg down in a falling, agitated market -> kept: the regime line confines the book to falling agitated bars.
- Comparison: faster legs against slower legs (drop per day since the last closing high, in 30-day daily swings) -> kept: LegFallSpeedInUsualMovesComponent measures exactly this, graded.
- Outcome: the coin rises over the next 5 days, more the faster the leg -> kept: 5-bar holding, long only.
- Verdict transfer: yes: the forecast is the idea's own speed measure inside its own regime, held for its own horizon.
Forecast: Inside the falling, agitated regime (added by code), one component gives the forecast: LegFallSpeedInUsualMovesComponent with a 90-day window for the closing high (its convention) and a 30-day swing. It is the fall from the highest close of the last 90 days, divided by the days since that high and by the std of the last 30 daily returns. It is standardised over its own past 90 values, so a leg falling at its usual speed reads about +10, and the reading is capped at 20. The forecast is never negative (long only). It is 0 at a fresh closing high and grows continuously as the leg falls faster per day in usual moves. Outside the regime it is 0.
Config: 122-03_fall-speed-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are regime bars on each window's non-overlapping 5-bar grid where the forecast is above 0. For each case, take the coin's 5-day return minus its mean 5-day return over all windows (holding the coin). Regress that excess return on the forecast. The measure is the slope's t, with the deviations summed per day.
- Supporting check: The mean excess 5-day return of the cases in the top third of the forecast is above 0.
- Confirm: The slope's t is 2 or more, and the top-third mean excess return is above 0.
- Reject: The slope's t is -2 or less.
- Inconclusive: A t between -2 and 2, or a t of 2 or more with the top-third mean at or below 0, is inconclusive. Fewer than 60 independent cases (distinct days) is also inconclusive, whatever the t.
