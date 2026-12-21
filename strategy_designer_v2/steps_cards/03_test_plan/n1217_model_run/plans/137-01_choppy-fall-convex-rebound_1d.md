---
idea: 137-01_choppy-fall-convex-rebound
brief: 137_choppy-deep-fall-convex-rebound
data-instruments: XRP, ATOM, ZEC, LDO, GRT, DOGE, TRX, NEAR, LTC, AAVE, ADA, BTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 6a88efaa337f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day in a choppy market, its fall counted in 20-day daily swings -> kept: the choppy regime is added by code, and the fall is the one-day return over the 20-day return standard deviation, kept only when it is negative.
- Comparison: the rise grows with the scaled fall squared, faster than in proportion -> kept: the forecast is the scaled fall squared, and the criterion tests the squared term against a proportional one.
- Outcome: the coin rises the next day -> kept: the horizon is 1 bar, long.
- Verdict transfer: yes: the convex rebound on choppy down days is measured exactly as stated, so a confirmed or rejected squared term confirms or rejects the idea.
Forecast: The forecast uses `VolatilityScaledReturnComponent` (period 1, vol_period 20), which is the day's return in usual 20-day daily moves. It is standardised over the past 60 values (min_periods 20), then negated so that a fall reads positive. It is then clipped at 0, so up days and flat days give 0 and the book is long only. Last, `signed_power` (exponent 2, pivot 20) squares the scaled fall: a half-move fall gives about 2, one usual move about 8, and about 1.6 moves or more reaches the cap of 20. The forecast is 0 on up days and grows continuously with the square of the fall. It acts only on choppy-regime bars, a regime added by code.
Config: 137-01_choppy-fall-convex-rebound_1d_config.json
Regime: choppy (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 1 bar
- Main measure: The cases are the recorded bars where `scaled_fall` last_history_value is below 0, with x = minus that value. On these cases, regress the next-day return minus the coin's mean daily return over all windows on x and x². The measure is the t of the x² coefficient, with errors clustered by day.
- Supporting check: The mean of the position × (next-day return − coin's mean daily return) over the regime's bars is above 0, with t of 2 or more.
- Confirm: The x² coefficient is positive with t ≥ 2, and the supporting check passes.
- Reject: The x² coefficient is negative with t ≤ −2, which means the rebound grows slower than in proportion. A deep-fall excess return (x ≥ 2) that is negative with t ≤ −2 also rejects.
- Inconclusive: Any x² t between −2 and 2, or a confirming x² term whose supporting check fails. The test needs at least 300 down-day cases, of which at least 30 have x ≥ 2; fewer is inconclusive.
