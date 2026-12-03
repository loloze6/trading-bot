---
idea: 087-02_agitated-push-off-low-continues
brief: 087_rising-agitated-short-push-continues
data-instruments: LTC, ETH, XMR, INJ, GRT, DOGE, XRP, TRX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a rising agitated market, the close stands far above its lowest close of the last 3 days, measured in 30-day daily swings -> adapted: "far" is a regime rule at 2 swings (the most common convention for "far" in standard deviations); inside that rule the position is graded by the distance.
- Comparison: the distance from the 3-day closing low, counted in the 30-day daily swing -> kept
- Outcome: the coin keeps rising over the next 3 days, more the farther it stands above the low -> kept
- Verdict transfer: yes: the same distance, horizon and direction are measured, and only inside the idea's own situation.
Forecast: The indicator is `VolatilityScaledDistanceFromHighComponent` with `extreme` "low", `source` "close", `period` 3, `exclude_current` 0, `vol_period` 30 and `base` "level". It reads (close − lowest of the last 3 closes) / that low / the standard deviation of the last 30 daily returns. It is 0 at the low and grows as the close stands higher above it. The detector puts a bar in the `trending` slot only when this distance is 2 swings or more; every other bar is flat, and code adds the rising-agitated regime on top. Inside the slot the forecast is the same distance, standardised against its own past 60 values. The target is lowered to 5 so that a 2-swing bar sits near 10 and does not sit at the cap. The forecast is then clipped at 0. It is always long, larger the farther the close stands above the low, and 0 outside the situation.
Config: 087-02_agitated-push-off-low-continues_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The 3-bar forward return from each case's signal bar, minus the coin's normal 3-bar drift over all windows. A case is a rise of the forecast of at least the band, one per 3-bar grid cell. Measured as a mean, with its t taken by day.
- Supporting check: Split the cases at their median forecast. The mean excess 3-bar return of the larger-forecast half minus that of the smaller half must be above 0.
- Confirm: The mean excess 3-bar return is positive with t ≥ 2, and the larger-forecast half beats the smaller half.
- Reject: The mean excess 3-bar return is negative with t ≤ -2.
- Inconclusive: Anything else is inconclusive, including a t between -2 and 2, or t ≥ 2 with the larger half not beating the smaller one. At least 30 cases on at least 30 separate days are needed; fewer is inconclusive.
