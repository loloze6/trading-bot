---
idea: 134-01_choppy-calm-slide-continues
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
- Situation: in a choppy, calm market, a coin whose 20-day return is negative -> kept: the regime line gives choppy calm, and the forecast is exactly 0 unless the 20-bar return is below 0.
- Comparison: a deeper 20-day fall against a shallower one -> adapted: the short position is graded by the depth of the 20-bar fall.
- Outcome: keeps falling over the next 10 days, more after a deeper fall -> kept: a short bet held 10 bars.
- Verdict transfer: yes: the test measures this situation, this direction and this horizon, with nothing replaced.
Forecast: The forecast uses one indicator, the 20-bar percent return (PriceEvolutionOnPeriodComponent, comparison_period 20). It is standardised against the mean absolute size of its own previous 60 values (min_periods 20), then clipped at a maximum of 0. When the 20-bar return is zero or positive, the forecast is 0 and the book is flat. When it is negative, the forecast is a short that grows in proportion to the depth of the fall, about -10 for a usual-sized fall and down to -20 at the cap. It never goes long. Code adds the choppy calm regime, so the book is flat outside that regime.
Config: 134-01_choppy-calm-slide-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The unusual move of the idea's cases, taken in the short direction. A case is a short bet: the forecast falls by at least 2 points, read once per 10-bar grid cell. For each case, take the coin's 10-bar return from the signal bar's close, minus the coin's normal 10-bar drift over all its windows. Average over the cases. Its t treats the cases of one day as a single piece of evidence. Measured before costs.
- Supporting check: On the non-overlapping 10-bar grid, keep the bars in the regime with a forecast below 0. Regress the coin's 10-bar return minus its drift on the forecast. The slope must be positive: a more negative forecast should be followed by a more negative return.
- Confirm: The idea is confirmed when both hold: - the mean unusual move in the short direction is above 0 with t ≥ 2; - the supporting check's slope is positive.
- Reject: The idea is rejected when the mean unusual move in the short direction is below 0 with t ≤ -2. That means coins rose beyond their drift after the slide.
- Inconclusive: Any result between those two is inconclusive, including: - a t between -2 and 2; - a confirming t whose slope is not positive. The test needs at least 30 cases falling on at least 20 distinct days; with fewer, the result is inconclusive.
