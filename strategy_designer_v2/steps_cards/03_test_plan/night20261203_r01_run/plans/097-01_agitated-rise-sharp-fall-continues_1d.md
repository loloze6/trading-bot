---
idea: 097-01_agitated-rise-sharp-fall-continues
brief: 097_rising-agitated-sharp-drop-extends
data-instruments: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin's 3-day fall in a rising, agitated market -> kept: the 3-day return in usual daily moves, short only when it is a fall; the brief's regime line keeps the market.
- Comparison: the fall's depth against the coin's usual daily move over the past 20 days -> kept: the 3-day return divided by the standard deviation of the last 20 daily returns.
- Outcome: the coin keeps falling over the next 10 days, further after a deeper fall -> kept: a short held 10 bars, sized by the depth.
- Verdict transfer: yes: the config measures exactly this depth inside this regime and bets on a 10-day further fall, so its verdict is the idea's.
Forecast: One component, `VolatilityScaledReturnComponent` (`period` 3, `vol_period` 20). It is the 3-day return divided by the usual daily move over the last 20 days. It is standardised over its own past 60 values and then clipped at a maximum of 0. The forecast is therefore 0 on any bar where the coin did not fall over 3 days. It is negative (short) after a 3-day fall, and grows in size linearly with the depth of the fall in usual moves, capped at -20. It never goes above 0 (short only). The brief's regime (rising agitated) is added by code, so the book is flat outside it.
Config: 097-01_agitated-rise-sharp-fall-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The unusual move per case, measured in the short direction. A case is a short bet: a fall of the forecast of at least the band, read once per non-overlapping 10-bar grid cell. The unusual move is the coin's 10-bar return from the signal's close minus the coin's normal 10-bar drift over all windows, signed for a short. Its mean is tested with a t that takes the cases of one day together, before costs.
- Supporting check: Split the cases at the median of |forecast| at the signal. The mean unusual move of the deeper half minus that of the shallower half must be above 0.
- Confirm: The mean unusual move is positive (the coin falls more than its drift), with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is negative (the coin rebounds against its drift), with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with the deeper half not falling further. The test also needs at least 30 cases on at least 30 distinct days, all coins and windows together; with fewer it is inconclusive.
