---
idea: 102-01_lower-shadow-length-rebound
brief: 102_choppy-agitated-lower-wick-rebound
data-instruments: XRP, ETH, XMR, INJ, GRT, DOGE, ADA, ZEC, BTC, AAVE, ATOM, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 214e3ad8e806
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a day with a long lower shadow, in a choppy agitated market -> adapted: the regime is added by code; "long" becomes a veto that the shadow is at least half the 20-day mean daily range (convention), and the position is graded by shadow length inside it.
- Comparison: shadow length against the coin's average daily range over the past 20 days -> kept
- Outcome: a rise over the next 3 days, larger the longer the shadow -> kept
- Verdict transfer: yes: the book is long only on long-shadow days in the idea's regime, sized by the idea's own ratio, and held for its 3-day horizon.
Forecast: The indicator is LowerWickComponent with `relative_to` "mean_range", `base_period` 20 and `exclude_current` 0. It measures the day's lower shadow, min(open, close) − low, in 20-day mean daily ranges. The regime detector vetoes, and so keeps flat, every bar whose shadow is under 0.5 mean ranges. On the remaining bars the shadow is standardised against its own past 60 values with target 5. A typical shadow of about 0.25 ranges therefore reads about 5, a qualifying shadow of 0.5 about 10, and a shadow of one full mean range about 20. A clip at 0 keeps the forecast long only. The forecast is positive only on long-shadow days in the regime and grows linearly with the shadow's length; it is zero everywhere else.
Config: 102-01_lower-shadow-length-rebound_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Cases are bars with forecast > 0, on each window's non-overlapping 3-bar grid. For each case, take the coin's 3-bar return from the case's close minus the coin's mean 3-bar return over all windows. The measure is the mean of these excess returns, with its t computed with cases of the same day summed.
- Supporting check: Across the cases, regress the excess 3-bar return on the raw shadow (`debug_info.components.wick.last_history_value`). The slope must be positive with t ≥ 1.
- Confirm: The mean excess return is positive with t ≥ 2, and the supporting slope is positive with t ≥ 1.
- Reject: The mean excess return is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a confirming mean whose slope check fails, and so is a sample with fewer than 30 cases or 20 distinct days.
