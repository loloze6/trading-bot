---
idea: 097-01_high-close-up-day-fade
brief: 097_choppy-calm-strong-close-fades
data-instruments: BTC, TRX, XMR, INJ, FIL, DOGE, ADA, LTC, GRT, ALGO, DOT, ATOM
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 645c671bd521
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: in a choppy, calm market, an up day that closes higher in its own day's range -> adapted: the brief's regime keeps choppy calm, and a regime rule keeps up days only (close above the prior close); inside them the short grows with the close's location in the day's range.
- Comparison: a larger fall than usual -> kept: each case's 2-day return is set against the coin's normal 2-day drift.
- Outcome: the price falls over the next 2 days, more the nearer the close is to the high -> kept: 2-bar forward return, short side, graded by close location.
- Verdict transfer: yes: the book shorts only choppy, calm up days, sized by the close's height in the range, and is judged on the 2-day fall against drift.
Forecast: The forecast exists only on up days, meaning the close is above the prior close. That condition is a regime rule using `UpCloseStreakLengthComponent` (side "up") at 1 or more. The code then adds the choppy-calm regime on top. Inside that regime, the forecast comes from `CloseLocationInRangeComponent` (reference "low"), which runs from 0 with the close at the day's low to 1 with the close at the high. It is standardised over 60 bars and then negated. The forecast is therefore never positive. It is near 0 when the up day closes at its low, about -10 at an average location, and down to -20 when the close is at the high. Its size grows linearly with the close's height in the range. On every other bar the forecast is 0.
Config: 097-01_high-close-up-day-fade_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 2 bars
- Main measure: The cases are the grid bars, on a non-overlapping 2-bar grid in each window, where the forecast is below 0. For each case, take the coin's 2-bar return from that close minus the coin's normal 2-bar drift, in the short direction (negated). The measure is the mean of this per case, with its t computed with same-day cases pooled.
- Supporting check: Split the cases at the median of |forecast|. The mean short-direction excess return of the top half minus that of the bottom half must be above 0.
- Confirm: The mean short-direction excess return is above 0 with t ≥ 2, and the supporting check passes (top half minus bottom half > 0).
- Reject: The mean short-direction excess return is below 0 with t ≤ -2: up days closing high rise more than drift.
- Inconclusive: A t between -2 and 2, or a confirming main measure whose check fails; at least 30 cases on at least 30 distinct days are required, otherwise the result is inconclusive.
