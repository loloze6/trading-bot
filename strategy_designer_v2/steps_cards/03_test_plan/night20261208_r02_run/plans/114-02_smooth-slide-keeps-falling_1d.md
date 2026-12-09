---
idea: 114-02_smooth-slide-keeps-falling
brief: 114_smooth-drift-continues-jumps-do-not
data-instruments: BTC, ATOM, XMR, AAVE, FIL, DOGE, CRV, ZEC, GRT, XRP, TRX, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 87456e3aeeef
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a coin has fallen over the past 28 days, by more the larger the fall -> adapted: the net fall is graded, and the forecast is zero when the 28-day return is not negative.
- Comparison: smoothness, meaning the net 28-day loss as a share of the summed absolute daily moves -> kept
- Outcome: the coin keeps falling over the next 14 days, more the larger and smoother the slide -> kept
- Verdict transfer: yes: the forecast is the 28-day return times its efficiency ratio, kept only on falls, and is judged on the next 14 days' returns.
Forecast: One component, EfficiencyWeightedReturnComponent with period 28 (28 daily bars). It computes the 28-day simple return times the raw Kaufman efficiency ratio. The ratio is the absolute net move divided by the sum of the absolute daily close changes. The value is standardised over its last 60 values (min_periods 20), then clipped at a maximum of 0. - After a 28-day fall, the forecast is negative (short). It grows in size with the depth of the fall and with how straight the path was. - After a rise or a flat window it is 0. - It is continuous through 0, so the position never jumps. - The idea is a graded lean on any fall, so no regime is used.
Config: 114-02_smooth-slide-keeps-falling_1d_config.json
Criterion:
- Horizon: 14 bars
- Main measure: The sample is the non-overlapping grid of 14-bar cells in each window (positions 0, 14, 28, ...), on cells where the forecast is below 0. - For each cell, take the coin's return from that close to 14 bars later, inside the window. - Subtract the coin's mean 14-bar return over all its windows, so holding the coin is not credited. - Multiply by -forecast/10. - The measure is the mean of these products, with its t computed with the cases of one day summed together.
- Supporting check: Split the negative-forecast cells at the median of |forecast|. The mean short-side excess return (drift removed) of the larger half, minus that of the smaller half, must be above 0.
- Confirm: The main measure's t is 2 or more (continuation in proportion to the smoothed fall), and the larger-forecast half earns more than the smaller half on the short side.
- Reject: The main measure's t is -2 or less, meaning the smooth slides reverse in proportion to the forecast.
- Inconclusive: Any of these cases decides nothing: - t between -2 and 2; - t of 2 or more but the supporting check fails; - fewer than 100 negative-forecast grid cells over all coins and windows; - cases falling on fewer than 60 distinct days.
