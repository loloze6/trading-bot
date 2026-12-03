---
idea: 099-01_close-location-two-day-fade
brief: 099_rising-calm-high-close-fade
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising calm market, how near the daily close sits to the day's high, on any day -> kept
- Comparison: the coin's return against its normal drift, and after high closes against after low closes -> kept
- Outcome: the nearer the close to the high, the larger the fall over the next two days -> kept
- Verdict transfer: yes: the forecast is the close's place in the day's range, inside the named regime, held two days, so a confirm or reject is about the idea itself.
Forecast: The forecast uses one indicator: the close's place in the day's high-low range, (close - low) / (high - low). It is 0 at the low and 1 at the high, and the code reads it on every day, up or down. `standardise` puts it on the scale of its last 60 values: about 10 at its usual level and up to 20, never negative. `negate` then makes it a short. So the forecast is 0 for a close at the day's low and grows smoothly more negative as the close nears the high, down to -20. It is never positive (the brief is short only). Step 3's code limits it to the rising calm regime; the book is flat outside it.
Config: 099-01_close-location-two-day-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The sample is the in-regime bars on a non-overlapping 2-bar grid in each window, using `regime_trend` rising and `regime_agitation` calm. For each case, take the coin's 2-bar forward return minus its normal 2-bar drift (its mean over all windows). Split the cases by close_loc's raw value (`last_history_value`) into the upper third and the lower third. The measure is the upper-third mean excess return minus the lower-third mean, with Welch's t.
- Supporting check: The book's timing gain on the regime's days must be above 0: its mean daily gain before costs minus the part from the market's own rise.
- Confirm: The idea is confirmed when the difference (upper minus lower third) is negative with Welch t ≤ -2 and the supporting check passes.
- Reject: The idea is rejected when the difference is positive with Welch t ≥ +2, meaning high closes are followed by stronger returns than low closes.
- Inconclusive: Any t between -2 and +2 is inconclusive, and so is a confirming t whose supporting check fails. The test needs at least 30 grid cases in each third (90 in-regime grid cases in all); with fewer, it is inconclusive.
