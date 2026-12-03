---
idea: 097-02_drop-from-recent-peak-extends
brief: 097_rising-agitated-sharp-drop-extends
data-instruments: XRP, ETH, ZEC, CRV, GRT, DOGE, TRX, XMR, INJ, BTC, ADA, ALGO
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 96a8bca727d3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: the close has dropped below its highest close of the past 5 days, in a rising agitated market -> kept (the drop below the prior 5-day closing high; the regime is added by code)
- Comparison: the drop measured against the average daily range of the past 20 days -> kept
- Outcome: the coin falls further over the next 10 days, and falls more after a deeper drop -> kept (short only; held 10 bars)
- Verdict transfer: yes: the forecast is the idea's own measure, short in proportion to the drop and held for its 10-day horizon, so a confirm or a reject here is a confirm or a reject of the idea.
Forecast: One component, `BreakoutInMeanRangesComponent`, with `side` "below", `source` "close", `extreme` "high", `period` 5, `high_current` 0, `base_period` 20 and `base_exclude_current` 0. Its value is max(0, highest close of the 5 prior days − today's close) divided by the mean daily high-low range of the last 20 days. It is 0 when the close is at or above that peak and grows linearly with the depth of the drop. It is standardised (window 60, min_periods 20), which puts a usual drop near 10, and then negated. The forecast is therefore 0 with no drop and grows more negative (a larger short) as the drop deepens, capped at −20. It is never positive, so the book is short only. The book holds nothing outside the rising agitated regime, which code adds.
Config: 097-02_drop-from-recent-peak-extends_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: The sample is regime bars where the forecast is not 0, on the non-overlapping 10-bar grid of each window. For each case, compute (forecast / 10) × (the coin's 10-bar return minus the coin's mean 10-bar return over all windows). Take the mean of these values and its t, with cases on the same day summed into one.
- Supporting check: Split the grid cases by depth at the median of |forecast|. Compute the Welch t of the excess 10-bar return of the deeper half minus that of the shallower half. The check passes when this difference is below 0, meaning deeper drops fall more.
- Confirm: The main measure's mean is positive with t ≥ 2, and the supporting check passes.
- Reject: The main measure's mean is negative with t ≤ −2. This means short positions sized by the drop lose against holding the coin, so the coin rebounds after drops.
- Inconclusive: Any main t between −2 and 2, or a main t ≥ 2 with the deeper half not falling more. The minimum is 30 grid cases with a nonzero forecast, on at least 30 distinct days; below that the result is inconclusive.
