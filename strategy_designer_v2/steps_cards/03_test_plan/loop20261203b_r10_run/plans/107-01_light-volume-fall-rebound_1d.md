---
idea: 107-01_light-volume-fall-rebound
brief: 107_choppy-calm-quiet-dip-recovers
data-instruments: BTC, TRX, ZEC, CRV, FIL, DOGE, INJ, LTC, ADA, GRT, AAVE, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, after a coin's 3-day fall -> adapted: "after the fall" becomes "while close is below its close 3 bars ago", a regime rule; code adds choppy calm.
- Comparison: volume over those 3 days, lighter against its own 20-day average -> adapted: log of 3-day over 20-day mean volume, graded, and the lighter it is the larger the long.
- Outcome: price rises over the next 5 days, more as the volume gets lighter -> kept: the long is held for 5 daily bars.
- Verdict transfer: yes: the test holds the same fall, the same volume comparison and the same 5-day rise in the same regime, graded as the idea says.
Forecast: The regime detector selects the bar only when the 3-day return, PriceEvolutionOnPeriodComponent with comparison_period 3, is below 0. Outside that, and outside choppy calm, the forecast is 0. Inside, one component sets the position: VolumeRatioComponent with period 20, short_period 3, exclude_current 0 and form "log", which is ln(mean 3-day volume / mean 20-day volume). It is standardised over 60 bars, negated so lighter volume reads positive, and clipped at 0 for long only. The forecast is 0 when the fall's volume is at or above its 20-day average. It grows continuously as the 3-day volume gets lighter, capped at 20, and is never negative.
Config: 107-01_light-volume-fall-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Cases are bars on the non-overlapping 5-bar grid of each window where regime is "mean_reversion", that is a 3-day fall in choppy calm. Each case's 5-bar forward return, minus the coin's mean 5-bar return over all windows, is regressed on the bar's forecast; the measure is the slope's t, by day.
- Supporting check: The mean excess 5-bar return of cases with forecast > 0 (light-volume falls) is above 0.
- Confirm: The slope's t is 2 or more and the light-volume cases' mean excess return is above 0.
- Reject: The slope's t is -2 or less.
- Inconclusive: Any slope t between -2 and 2, or a positive slope with a light-case mean at or below 0, is inconclusive. So is any result with fewer than 30 cases with forecast > 0, or fewer than 60 cases in all.
