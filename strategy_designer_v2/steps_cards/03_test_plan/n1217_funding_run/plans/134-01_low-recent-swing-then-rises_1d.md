---
idea: 134-01_low-recent-swing-then-rises
brief: 134_quiet-coins-outdrift-agitated-lag
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 722ac2442569
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's 20-day swing sits low (or high) within its own past year's range -> kept: the rank of today's 20-day return standard deviation among its last 365 daily values, unsmoothed, graded both ways.
- Comparison: the coin's own past year of 20-day swings, and its usual daily drift -> kept: the rank is over the coin's own 365 days, and the drift is removed in the criterion.
- Outcome: the coin rises above its usual drift over the next 7 days (a high swing falls behind) -> kept: the 7-bar return minus the coin's mean 7-bar return, long when the swing is low and short when it is high.
- Verdict transfer: yes: the forecast is the idea's own graded, two-sided ordering, judged on the idea's 7-day excess return.
Forecast: `VolatilityPercentileRegimeComponent` (vol_period 20, lookback_period 365, smooth_period 1) gives p. At `smooth_period` 1 the smoothing is off, so p is the unsmoothed rank, above 0 and up to 1, of today's 20-day return standard deviation among the coin's last 365 daily values. p is standardised over 365 bars and negated, then averaged with equal weight with the standardised constant `BuyAndHoldStrategy` (+10). The forecast is (10 − 10·p/mean past |p|)/2: - it is zero when the rank equals its usual level over the past year; - it is positive and grows toward +5 as the swing ranks lower (quiet: long); - it is negative down to −5 as the swing ranks higher (agitated: short). It is graded and continuous, and it acts on every bar with no regime.
Config: 134-01_low-recent-swing-then-rises_1d_config.json
Criterion:
- Horizon: 7 bars
- Main measure: The slope of the coin's 7-bar forward return on the forecast, pooled over all coins and windows. - The forward return is close[t+7]/close[t] − 1 minus the coin's mean 7-bar return over all its windows (holding the coin). - Cases are the non-overlapping grid of bars 0, 7, 14, … of each window. - The t uses standard errors clustered by date, so cases on the same day across coins count as one piece of evidence. - Measured before costs.
- Supporting check: The mean excess 7-bar return of cases with a positive forecast (quiet) is above 0, and that of cases with a negative forecast (agitated) is below 0.
- Confirm: The slope's t is 2 or more AND the supporting check passes on both sides.
- Reject: The slope's t is −2 or less: quieter coins do measurably worse than their drift and agitated coins measurably better.
- Inconclusive: Any of these is inconclusive, and none is a reject: - a slope t between −2 and 2; - a t of 2 or more where one side's mean has the wrong sign. At least 300 grid cases on at least 150 distinct dates are needed for a verdict; fewer is inconclusive.
