---
idea: 096-02_close-below-high-decline
brief: 096_choppy-calm-upper-wick-fades
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, the day's close sits far below its high -> kept: the regime is added by code, and inside it the high-to-close distance is the graded strength.
- Comparison: the distance is measured against the coin's average daily high-to-low range over the past 30 days -> kept: the mean range of the 30 prior days is the divisor.
- Outcome: the coin falls over the next 3 days, more for a longer shadow -> kept: a short position held 3 bars, sized by the scaled shadow.
- Verdict transfer: yes: the config measures the idea's own quantity, in its regime and over its horizon, so a confirm or a reject carries over to the idea.
Forecast: The forecast uses one component, `BreakoutInMeanRangesComponent`, with `period` 1, `side` "below", `high_current` 1, `source` "high", `extreme` "high", `base_period` 30 and `base_exclude_current` 1. Its raw value is (high[t] − close[t]) divided by the mean daily high-to-low range of the 30 days before t. It is 0 when the close is at the high and grows linearly as the close sits farther below the high. It is standardised over its own past 60 values (target 10, cap 20) and then negated. The forecast is never positive (short only). It is near 0 when the close is at the day's high, about −10 for a usual high-to-close distance, and down to −20 for a distance twice usual or more. Outside the choppy, calm regime the book is flat; step 3's code adds that regime.
Config: 096-02_close-below-high-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Use the in-regime bars on a non-overlapping 3-bar grid, one grid per window. Regress the coin's 3-day forward return, minus that coin's mean 3-day return over all windows, on the standardised shadow size (the absolute value of `post_pipeline_value` of `shadow`). Report the slope's t.
- Supporting check: The mean of position × (3-day forward return minus the coin's mean 3-day return) over the same cases is above 0, so the short beats holding the coin.
- Confirm: The slope's t is −2 or lower (a longer shadow is followed by a lower excess return), and the supporting check passes.
- Reject: The slope's t is +2 or higher (a longer shadow is followed by a higher excess return).
- Inconclusive: A slope t between −2 and +2 is inconclusive. A t of −2 or lower with the check failing is also inconclusive. The test needs at least 100 independent in-regime grid cases across coins and windows; fewer is inconclusive.
