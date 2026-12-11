---
idea: 087-01_near-month-high-close-falls
brief: 087_falling-agitated-near-month-high-fades
data-instruments: BCH, AVAX, XMR, INJ, GRT, DOGE, FIL, LTC
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: exact
catalogue: 9b3430d1596d
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: falling, agitated market; the gap between the close and its 30-day highest close -> kept: the regime line confines the book, and the gap is measured as the proximity to the 30-day closing high (1/(1+gap %)), which falls steadily as the gap grows.
- Comparison: closes near the month's best close against closes far from it -> kept: the short position is larger the smaller the gap, so near and far are compared by size.
- Outcome: a larger fall over the next 3 days -> kept: the book holds for 3 daily bars, short only.
- Verdict transfer: yes: the test measures this gap against this fall at this horizon, so its result is the idea's result.
Forecast: One indicator, DistanceFromHighComponent: 30 bars, closes, bar t included, proximity form, power 1. It gives 1/(1+D), where D is the close's percent distance below its highest close of the last 30 days. Its value is 1 at the high and falls toward 0 as the gap widens. It is standardised against its own past 60 values (about +10 at its usual level, capped at 20), then negated. The forecast is therefore never positive: it is short on every bar of the regime. The short is largest when the close sits at or near its 30-day closing high and shrinks smoothly as the close falls further below it. It is never exactly zero inside the regime, because the idea grades a steady relation rather than naming an extreme. Step 3's code keeps the book flat outside the falling, agitated regime.
Config: 087-01_near-month-high-close-falls_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: falling agitated (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: Use the bars where the forecast is non-zero, on a non-overlapping 3-bar grid inside each window. Split them into thirds of |forecast|, pooled over coins. For each case, take the coin's 3-bar return minus its mean 3-bar return over all windows. Compute the Welch t of the top-third mean excess return minus the bottom-third mean.
- Supporting check: The top third's mean excess 3-bar return is below 0, so its short gains against holding the coin, before costs.
- Confirm: The difference (top minus bottom) is negative with Welch t ≤ -2, and the top third's mean excess return is below 0.
- Reject: The difference is positive with Welch t ≥ +2: closes near the high are followed by smaller falls or larger rises than closes far from it.
- Inconclusive: Any t between -2 and +2, or a confirming t whose check fails. The test is inconclusive with fewer than 30 cases in either the top or the bottom third.
