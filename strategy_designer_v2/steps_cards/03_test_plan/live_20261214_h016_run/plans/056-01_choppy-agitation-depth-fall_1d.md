---
idea: 056-01_choppy-agitation-depth-fall
brief: 056_choppy-agitated-downdrift-sells-off
data-instruments: BTC, ETH, LTC, XMR, XRP, ZEC, ADA, DOGE, LINK, TRX, UNI, AAVE, AVAX, SOL, INJ, NEAR, SUI, TAO, ONDO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy, agitated market where the coin's 30-day swing stands above its usual swing -> kept: the header's regime holds the market condition, and inside it the excess swing over usual is graded from zero.
- Comparison: the coin's usual swing over the past year -> kept: the standard deviation of the last 365 daily returns is the baseline for the 30-day swing.
- Outcome: a larger fall over the next 20 days -> kept: the short position grows with the excess swing and is held for 20 bars.
- Verdict transfer: yes: the test measures this swing excess, in this regime, against this outcome over this horizon, so its confirm or reject is the idea's.
Forecast: One component, `RecentToPriorVolatilityRatioComponent` with `vol_period` 30, `base_period` 365, `base_lag` 0 and `form` "centred". It is the standard deviation of the last 30 daily returns divided by that of the last 365, minus 1: 0 when the swing equals its usual level, positive above it. The value is standardised against its own past (window 365, min_periods 91), then negated, then clipped at a maximum of 0. The forecast is short and grows in size as the 30-day swing rises further above its past-year level. It is 0 when the swing is at or below its usual level and never goes positive. The book is flat outside choppy agitated bars (the regime added by code).
Config: 056-01_choppy-agitation-depth-fall_1d_config.json
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 20 bars
- Main measure: The bars used are the choppy agitated bars (from the `regime_trend` and `regime_agitation` columns) on each window's non-overlapping 20-bar grid. On them, regress the coin's 20-bar forward return minus its mean 20-bar return over all windows (holding the coin) on the bar's forecast. Report the slope's t, with cases on the same day summed into one piece of evidence. A positive slope means a deeper short is followed by a larger fall than usual.
- Supporting check: Compute the mean before-cost gain over the same cases, measured against holding: -|forecast| × the excess 20-bar return. It must be above 0.
- Confirm: The idea is confirmed when the slope's t is at least +2 and the supporting gain is above 0, with at least 30 independent cases.
- Reject: The idea is rejected when the slope's t is -2 or lower, that is, larger swing excess is followed by smaller falls or by rises, with at least 30 independent cases.
- Inconclusive: These results neither confirm nor reject: - any slope t between -2 and +2; - a t of +2 or more whose supporting gain is not above 0; - fewer than 30 independent in-regime cases.
