---
idea: 099-02_range-scaled-slide-continues
brief: 099_choppy-calm-depth-below-high-falls
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 84986dbe897f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy calm market, with the close below its highest close of the past 30 days -> kept: the regime is the header's `choppy calm`, and the depth is graded inside it.
- Comparison: the gap is counted in units of the 30-day average daily range -> kept: (30-bar highest close − close) / mean(high − low) over 30 bars.
- Outcome: a larger fall over the next 5 days the larger the gap -> kept: a short position, graded by the depth, held for 5 bars.
- Verdict transfer: yes: the forecast is exactly the idea's depth measure, inside its regime, short only and held for the idea's horizon, so the test's result is the idea's result.
Forecast: The forecast uses one component, BreakoutInMeanRangesComponent. It has side "below", source "close", extreme "high", period 30 with the current bar included, and base_period 30. Its value is the distance of the close below its highest close of the last 30 days, divided by the mean daily high−low range of the last 30 days. The value is standardised over the 60 values before it (min 20) and then negated. The forecast is therefore 0 at a new 30-day closing high and grows more negative (a larger short) as the slide deepens, about −10 at the usual depth and capped at −20. It is never positive, as the brief's short-only side requires. Step 3's code adds the choppy-calm regime, and outside it the book is flat.
Config: 099-02_range-scaled-slide-continues_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: Take the regime's bars on a non-overlapping 5-bar grid in each window. For each, take the coin's 5-bar forward return minus its normal 5-bar drift (the mean over all its windows). Regress that on the depth (`debug_info.components.depth_below_high.last_history_value`). The measure is the slope's t, with cases on the same day summed together.
- Supporting check: The mean excess 5-bar return of the cases in the deepest third of depth is below 0.
- Confirm: The slope is ≤ 0 with t ≤ −2, so deeper slides are followed by larger falls than the coin's drift. The supporting check must also pass.
- Reject: The slope is > 0 with t ≥ +2, so deeper slides are followed by rebounds relative to drift.
- Inconclusive: Any slope with |t| < 2 is inconclusive, and so is a confirming slope whose deepest third is not below drift. A verdict needs at least 100 non-overlapping cases spread over at least 30 distinct days. Fewer than that is inconclusive.
