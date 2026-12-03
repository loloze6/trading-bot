---
idea: 096-01_wide-low-close-day-continues-down
brief: 096_calm-uptrend-shock-deleveraging
data-instruments: BTC, TRX, XMR, CRV, FIL, DOGE, AAVE, INJ, ADA, ETH, ZEC, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a down day in a rising calm market, with a range wide against its past 30-day usual range and a close near its low -> adapted: the down day is a regime rule; width and low close are graded together as (high − close) / mean 30-day range.
- Comparison: wider than the coin's usual daily range over the past 30 days -> kept: the base is the mean high-to-low range of the 30 prior days.
- Outcome: a further fall over the next 5 days, larger for wider days -> kept: a graded short held for 5 bars, measured against the coin's drift.
- Verdict transfer: yes: the test holds a short only on rising calm down days, sized by the day's width and low close, so its 5-day result is the idea's result.
Forecast: The forecast is computed only on rising calm bars where the close is below the prior close; the code adds the regime, and a detector rule on the 1-bar return adds the down-day condition. Every other bar is flat. On those bars the forecast uses `BreakoutInMeanRangesComponent` with `period` 1, `high_current` 1, `source` "high", `extreme` "high", `side` "below", `base_period` 30 and `base_exclude_current` 1. This gives (high − close) / mean(high − low over the 30 prior days), which is the close's position near the low times the day's range in usual ranges. The value is standardised (window 60, min_periods 20). It then goes through `signed_power` with exponent 3 and pivot 20, the strongest graded dead zone, so ordinary down days give a near-zero forecast. The result is negated. The forecast is never positive: it is near 0 on mild down days and goes to about −20 for a day roughly twice as wide as usual that closes at its low.
Config: 096-01_wide-low-close-day-continues-down_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: rising calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: The unusual move of the cases (bets: forecast falls of at least 2 points, one per 5-bar grid cell) in the short direction. This is the 5-bar return from the signal bar's close minus the coin's normal 5-bar drift over all windows, negated. Its t is computed with the cases of one day pooled.
- Supporting check: The mean unusual move of cases in the top half of |forecast| at the signal bar minus that of the bottom half (wider, lower-closing days fall more).
- Confirm: The main measure has a positive mean with t ≥ 2, and the supporting check's difference is above 0.
- Reject: The main measure has t ≤ −2, meaning these days rebound against the coin's drift.
- Inconclusive: Anything else, including t between −2 and 2, or t ≥ 2 with the supporting difference ≤ 0. At least 30 cases on at least 30 distinct days are needed; with fewer, the result is inconclusive.
