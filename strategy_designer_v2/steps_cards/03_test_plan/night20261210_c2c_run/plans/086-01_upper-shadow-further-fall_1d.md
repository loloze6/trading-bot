---
idea: 086-01_upper-shadow-further-fall
brief: 086_falling-agitated-rejected-rally-wick
data-instruments: BCH, AVAX, XMR, INJ, GRT, DOGE, FIL, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 250681c88407
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a falling, agitated market, a day's upper shadow measured against the coin's usual daily range over the past 30 days -> kept: the regime is added by code, and the shadow is measured in mean prior 30-day bar ranges.
- Comparison: the longer the shadow, the larger the fall -> adapted: the short position is graded by the shadow's length.
- Outcome: the coin falls over the next 3 days -> kept: a short held for 3 daily bars.
- Verdict transfer: yes: the forecast shorts in proportion to the idea's own measure, only inside its regime, over its 3-day horizon.
Forecast: One component, `UpperWickComponent`, with `relative_to` "mean_range", `base_period` 30 and `exclude_current` 1. It reads high[t] minus the higher of open and close, divided by the mean high-low range of the 30 prior days. The component is standardised over its last 60 values (min_periods 20), so a typical shadow reads about 10, capped at 20. It is then negated, so the forecast is short only. The forecast is 0 when the day has no upper shadow, and it grows more negative as the shadow lengthens relative to its usual size. It is never positive. Outside the falling, agitated regime the code keeps the book flat.
Config: 086-01_upper-shadow-further-fall_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The cases are regime bars with a forecast below 0, sampled on each window's non-overlapping 3-bar grid. For each case, take the coin's 3-day return minus the coin's mean 3-day return over all windows (holding). Regress that excess return on the size of the forecast (abs of `post_pipeline_value`) and test the slope with its t.
- Supporting check: The short position's mean excess gain on the same cases must be above 0. Each case's gain is -(abs forecast / 10) × the excess 3-day return.
- Confirm: The slope's t is -2 or less (longer shadows are followed by larger excess falls), and the supporting check's mean is above 0.
- Reject: The slope's t is +2 or more (longer shadows are followed by larger excess rises).
- Inconclusive: A slope t between -2 and +2 is inconclusive. A slope t of -2 or less is also inconclusive when the supporting check fails. Fewer than 50 non-overlapping cases is inconclusive whatever the t.
