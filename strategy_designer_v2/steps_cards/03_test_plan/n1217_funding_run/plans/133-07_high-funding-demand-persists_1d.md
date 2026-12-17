---
idea: 133-07_high-funding-demand-persists
brief: 133_crowded-funding-unwinds
data-instruments: XRP, NEAR, ZEC, AAVE, FIL, DOGE, XMR, BCH, ATOM, LTC, INJ, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: ab88bc1f3c30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the coin's average funding rate over the last day -> kept: FundingRateComponent `period` 1 on 1d bars is the day's funding.
- Comparison: its own average over the past 90 days, the further above the more -> kept: `base` "prior_mean", `base_period` 90 gives the gap to the 90 prior days, graded by size.
- Outcome: price rises over the next 7 days -> kept: 7 daily bars, long when the gap is positive.
- Verdict transfer: yes: the forecast is exactly the funding gap, and it is judged on the coin's next 7 days against the coin's usual 7-day move.
Forecast: The forecast uses one component, `FundingRateComponent`, with `period` 1, `base` "prior_mean" and `base_period` 90. Its raw value is the mean daily funding of the 90 days before today minus today's funding, in basis points. It is standardised over its last 91 values and then negated. The forecast is therefore positive, a long, when today's funding sits above its 90-day average, and negative, a short, when it sits below. It is 0 when the two are equal. Its size grows linearly with the gap, scaled by the gap's usual size, and is capped at ±20. There is no regime: it acts on every bar.
Config: 133-07_high-funding-demand-persists_1d_config.json
Criterion:
- Horizon: 7 bars
- Main measure: The slope of the coin's 7-bar forward return, close[t+7]/close[t] − 1 minus the coin's mean 7-bar return over all windows, regressed on the forecast at bar t. It is pooled over all coins on the non-overlapping 7-bar grid of each window. Its t is computed with cases of the same day taken together.
- Supporting check: none
- Confirm: The slope is positive with t ≥ 2: excess 7-day returns grow with the size of the funding-above-average forecast.
- Reject: The slope is negative with t ≤ −2: the higher funding sits above its average, the worse the coin does, which is the brief's crowding view.
- Inconclusive: A slope with |t| < 2, whatever its sign, is neither a confirm nor a reject. The same holds for fewer than 300 non-overlapping cases with a nonzero forecast, or fewer than 100 distinct days.
