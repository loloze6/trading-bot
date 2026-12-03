---
idea: 096-03_close-near-holders-cost
brief: 096_calm-downtrend-average-retest-fades
data-instruments: BTC, ADA, XMR, AAVE, FIL, DOGE, GRT, XRP, ALGO, INJ, LTC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: d3495faf5f30
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a falling, calm market, with the close below its 200-day volume-weighted average price -> adapted: the regime comes from the header, and "below the VWAP" is kept by the component, which reads 0 at or above the VWAP; the closeness is graded.
- Comparison: closer below the VWAP against farther below it -> kept: the position grows as the close nears the 200-day VWAP from below.
- Outcome: the coin falls over the next 5 days, more when closer -> kept: short, held 5 bars, judged against the coin's own drift.
- Verdict transfer: yes: the forecast is the idea's proximity measure inside its own regime, short and graded, so a confirm or reject of its gains is a confirm or reject of the idea.
Forecast: One component, `VwapBelowProximityComponent` with period 200: 1/(1+D), where D is the percent gap of the close below the 200-day close-volume VWAP. It is 0 at or above the VWAP. It is standardised against its own past 200 values (min_periods 50) and then negated. Inside the falling-calm regime, which code adds, the forecast is therefore 0 when the close is at or above the VWAP. Below the VWAP it is negative (short), and the short grows the nearer the close sits to the VWAP: a close 1% below gives about 5 times the short of a close 10% below. It is never positive (short only), and it is flat outside the regime.
Config: 096-03_close-near-holders-cost_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The cases are the bars where the forecast is below 0, taken on the non-overlapping 5-bar grid of each window. For each case, take the coin's 5-bar forward return, subtract the coin's mean 5-bar return over all windows, and flip the sign so that a fall counts as a gain. Regress this short-signed excess return on |forecast|. The standard error treats cases of the same date as one (deviations summed per day).
- Supporting check: The |forecast|-weighted mean of the short-signed excess return over the same cases is above 0.
- Confirm: The slope on |forecast| has t ≥ 2 (nearer the VWAP, a larger fall beyond drift), and the weighted mean excess return is above 0.
- Reject: The slope on |forecast| has t ≤ -2 (nearer the VWAP, a smaller fall or a rise beyond drift).
- Inconclusive: Any slope with t between -2 and 2 is inconclusive. A slope with t ≥ 2 whose weighted mean is not above 0 is also inconclusive. The test needs at least 30 cases falling on at least 30 distinct days; with fewer, it is inconclusive.
