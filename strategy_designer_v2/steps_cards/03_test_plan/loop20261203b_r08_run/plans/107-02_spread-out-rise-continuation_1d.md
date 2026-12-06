---
idea: 107-02_spread-out-rise-continuation
brief: 107_rising-calm-steady-up-days-continue
data-instruments: XRP, ATOM, XMR, AAVE, GRT, DOGE, LTC, FIL, CRV, TRX, BCH, ETH
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising, calm market, a coin's 20-day rise. -> kept: the 20-day rise is read by `TopGainsShareOfRiseComponent` (period 20), and the rising, calm regime is added by code.
- Comparison: the smaller the part of the rise from its three largest up days, the more it rises. -> kept: `form` "residual" (k 3) is 1 minus that part, graded and larger for a steadier rise.
- Outcome: the coin rises more over the next 10 days. -> kept: 10 bars on daily bars, long only.
- Verdict transfer: yes: the forecast is exactly the idea's measure, so the test confirms or rejects the idea itself.
Forecast: The forecast is the share of the coin's 20-day rise that does not come from its 3 largest up days, `TopGainsShareOfRiseComponent` (period 20, k 3, form "residual"). It is standardised against its last 60 values, with min_periods 20. It is 0 when the 20 days did not rise or when the 3 largest up days carry all of the rise. It grows towards about +20 as the rise spreads over many small up days, averaging about +10. It is never negative (long only). The book holds nothing outside the rising, calm regime, which code adds.
Config: 107-02_spread-out-rise-continuation_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Use the rising, calm bars only (read from `regime_trend` and `regime_agitation`), on a non-overlapping 10-bar grid in each window. Regress each coin's 10-bar forward return, minus that coin's mean 10-bar return over all windows, on the recorded `forecast`. Report the slope's t, with cases on the same day taken together.
- Supporting check: On the same grid cells, the forecast-weighted mean of the excess 10-bar return is above 0.
- Confirm: The slope's t is 2 or more and the supporting check passes.
- Reject: The slope's t is -2 or less.
- Inconclusive: A slope t between -2 and 2, or a t of 2 or more with the check failing. Either reading also needs at least 30 independent grid cells in the regime with a forecast above 0.
