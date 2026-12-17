---
idea: 134-03_choppy-calm-orderly-slide-continues
brief: 134_choppy-calm-unforced-slide-continues
data-instruments: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, a coin whose 20-day close fell -> kept: the forecast is zero unless the 20-day return is negative, and code adds the choppy calm regime.
- Comparison: the fall came as many small down days rather than a few large ones -> adapted: graded by the share of the 20 days' losses not carried by the 3 largest down days.
- Outcome: keeps falling over the next 10 days, more so the more evenly the fall is spread -> kept: short over 10 bars, sized by that evenness.
- Verdict transfer: yes: the test measures the idea's own fall and evenness over its own horizon, and the only change is the allowed grading of "many small rather than a few large".
Forecast: The one indicator is LossShareBeyondLargestComponent with period 20 and k 3. Its value is 1 minus the share of the 20-day summed one-day losses carried by the 3 largest losses, signed by the 20-day net return. It is negative over a net fall, nearer -1 the more evenly the losses spread, and positive over a net rise. The value is standardised against its past 60 values and clipped at a maximum of 0. The forecast is therefore 0 when the 20 days did not fall. Over a fall it is negative (short), and its size grows as the losses spread over more small days. It never goes long.
Config: 134-03_choppy-calm-orderly-slide-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Each case is a short bet: a fall of the forecast of at least 2 points, read once per non-overlapping 10-bar grid cell inside each window. For each case, take the coin's 10-bar return from the signal bar, minus the coin's mean 10-bar return over all windows, signed short. The measure is the mean of this over the cases, with its t computed with cases summed per day. This is before costs.
- Supporting check: Split the cases at the median absolute forecast. The mean excess short return of the larger-forecast half, minus that of the smaller half, must be above 0.
- Confirm: The mean excess short return has t ≥ 2, and the supporting check shows a difference above 0.
- Reject: The mean excess short return has t ≤ -2, meaning the coins rebound against the short.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a t ≥ 2 when the check fails. Fewer than 30 cases, or cases falling on fewer than 30 distinct days, is also inconclusive.
