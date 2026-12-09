---
idea: 115-01_choppy-deep-below-high-slides
brief: 115_choppy-deep-under-month-high-slides
data-instruments: BTC, DOT, ZEC, INJ, GRT, DOGE, ADA, BCH, LTC, XMR, AVAX, TRX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 77c3a6dd5fd7
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy market, the close sits below its highest close of the past 30 days -> kept: the choppy regime is the condition (header regime), and the depth is the 30-day closing-high distance.
- Comparison: the further below the high, the larger the fall, with most of it at the deepest distances -> adapted: the position is graded by depth, with the strongest graded dead zone, so it stays near zero near the high and grows steeply at the deepest.
- Outcome: the price falls over the next 10 days -> kept: a short position held 10 daily bars, judged on the 10-bar return against the coin's drift.
- Verdict transfer: yes: the test measures this depth, in this regime, against this 10-day fall, so a confirm or a reject carries over to the idea.
Forecast: One indicator, the percent distance of the close below its highest close of the last 30 daily bars (bar t included). It is 0 at the high and grows more negative as the close sits deeper below it. It is standardised over its own last 60 values, so an average depth reads about -10. A signed_power with exponent 3 and pivot 20 then damps ordinary depths almost to zero: an average depth gives about -2.5, and twice the average depth gives -20. The forecast is never positive, so the strategy is short only. It is 0 at the month high, and the short grows steeply with depth. It acts only in the choppy regime, which step 3's code adds.
Config: 115-01_choppy-deep-below-high-slides_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The cases are the non-overlapping 10-bar grid bars of each window that are in the choppy regime with forecast < 0. Among them, take the deepest fifth by forecast (the largest shorts). For each, compute the 10-bar return minus the coin's mean 10-bar return over all windows, in the short direction (sign flipped). Measure the mean of these values and its t, with cases on the same day summed into one.
- Supporting check: The same short-direction excess return, averaged over the deepest fifth, is larger than its average over the shallower half of the cases (difference deepest minus shallow above 0).
- Confirm: The main mean is positive with t ≥ 2, and the supporting check passes.
- Reject: The main mean is negative with t ≤ -2: deep closes in choppy markets rise more than the coin's drift over the next 10 days.
- Inconclusive: Any t between -2 and 2 is inconclusive, as is a confirm-level t whose check fails. The test needs at least 30 independent days among the deepest-fifth cases; with fewer it is inconclusive.
