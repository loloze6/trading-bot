---
idea: 135-02_choppy-calm-range-widening-falls
brief: 135_choppy-calm-waking-swing-breakdown
data-instruments: LTC, ALGO, XMR, CRV, FIL, DOGE, ETH, XRP, ATOM, GRT, LDO, AVAX
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: df146a03ad6f
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, the daily high-to-low range over the last 10 days has grown against its 90-day average -> adapted: the regime is added by code, and the widening is graded as the mean relative range over 10 days divided by the 90-day mean, minus 1.
- Comparison: the last 10 days' range against the past 90 days' range -> kept
- Outcome: the larger the widening, the larger the fall over the next 10 days -> kept
- Verdict transfer: yes: the forecast is the idea's widening, held for its 10-day horizon inside its regime.
Forecast: The forecast uses one indicator, `MeanBarRangeRatioComponent`, with long_period 90, short_period 10, range "relative" and form "expansion". It is the mean of (high − low) / close over the last 10 days, divided by the same mean over 90 days, minus 1. It is standardised against its own past 90 values, then negated, then clipped at 0, so it is never positive. The forecast is 0 when recent ranges are at or below their 90-day average. It turns more negative, a larger short, the more the 10-day range has widened. The book holds nothing outside the choppy, calm regime, which code adds.
Config: 135-02_choppy-calm-range-widening-falls_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 10 bars
- Main measure: Use a grid of non-overlapping bars every 10 bars in each window, keeping grid bars in the regime where the forecast is below 0. On each, take the coin's 10-bar return minus its normal 10-bar drift (holding the coin, over all windows), with the sign flipped for the short side. Then take the mean of that, weighted by |forecast|, and its t, with cases of one day pooled.
- Supporting check: On the same cases, regress the excess 10-bar return on |forecast|. The slope must be negative with t ≤ -1: larger widening, larger fall.
- Confirm: The weighted mean short-side excess return is above 0 with t ≥ 2, and the supporting check passes.
- Reject: The weighted mean short-side excess return is below 0 with t ≤ -2, meaning the coin rose beyond its drift after widening.
- Inconclusive: Any t between -2 and 2 is inconclusive. So is a confirming main measure whose slope check fails, or fewer than 30 independent cases (grid days) with a forecast below 0.
