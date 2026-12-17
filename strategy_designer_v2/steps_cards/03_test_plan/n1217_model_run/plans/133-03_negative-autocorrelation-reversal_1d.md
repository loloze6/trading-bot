---
idea: 133-03_negative-autocorrelation-reversal
brief: 133_rolling-autocorrelation-sign-persists
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: missing-components
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: rolling 60-day lag-one autocorrelation of daily returns is negative -> kept: `VarianceRatioComponent` (k 2, window 60) is 1 + that coefficient, so a regime rule VR < 1 holds it.
- Comparison: none -> kept
- Outcome: next day reverses the last day's move, more so as the coefficient is more negative and the last move larger -> replaced: the config averages components and cannot multiply the last move by the coefficient, so only the last move's size could grade the position.
- Verdict transfer: no: a forecast graded by the last move alone cannot test the claim that the reversal grows with the coefficient's size.
Reason: The situation is buildable as a regime (VR(2) over 60 bars below 1), but the forecast is a product: the last day's return times the coefficient's size. Neither the weighted mean nor any transform can multiply two components, and no catalogue component computes this product.
