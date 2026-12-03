---
idea: 102-03_absorbed-probe-below-range
brief: 102_choppy-calm-lower-wick-rises
data-instruments: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, a day's low falls below the prior 20-day lowest low and the close is back above it -> adapted: the regime is added by code; the pierce-and-reclaim is a detector rule, so "after X" becomes "while X" (that day only), held by the horizon.
- Comparison: the close's height above the earlier 20-day low, against the 20-day average daily range -> kept.
- Outcome: a rise over the next 3 days, larger for a larger reclaim -> kept.
- Verdict transfer: yes: the book is long only on pierce-and-reclaim days in a choppy, calm market, sized by the reclaim in mean ranges and held 3 days, which is the idea as stated.
Forecast: The regime detector selects only the days whose low went under the lowest low of the prior 20 days and whose close is at or above that low (`ReclaimedPriorLowPierceDepthComponent`, period 20, above 0). Code adds the choppy-calm vetoes on top. The book is flat on every other day. On a selected day the forecast is `BreakoutInMeanRangesComponent`: the close minus the prior 20-day lowest low (bars t-20..t-1), divided by the 20-day mean daily range. It is standardised over its 60 past values. It is never negative: 0 with the close exactly at the old low, and growing linearly the further the close sits back above it, up to the cap of 20.
Config: 102-03_absorbed-probe-below-range_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The unusual move per case. A case is a signal bar, where the forecast rises by at least 2. The move is the coin's return from that close over 3 bars, minus the coin's mean 3-bar return over all its windows (non-overlapping grid). Its t is computed with cases on the same day summed into one.
- Supporting check: Split the cases at their median forecast. The upper half's mean unusual move minus the lower half's must be above 0.
- Confirm: The mean unusual move is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The mean unusual move is below 0 with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or a confirming t with a failed supporting check. Fewer than 30 cases (signal days) is also inconclusive, whatever the t.
