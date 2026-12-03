---
idea: 103-02_wide-down-day-rise
brief: 103_choppy-calm-wide-day-attention-lift
data-instruments: BCH, ATOM, ZEC, INJ, GRT, DOGE, ETH, DOT, XRP, XMR, ALGO, CRV
data-bar: 1d
data-period: folds A, B, C, D
outcome: plan
fit: adapted
catalogue: 84bfb0b500b3
regime-method: standard {"trend": {"mean": 200, "hold": 20}, "agitation": {"swing": 90, "year": 365, "hold": 20}}
---
Fidelity:
- Situation: a choppy, calm market and a day that closes down with a range wide against its past 20-day average range -> adapted: choppy calm is the header regime; "closes down and wider than average" is a regime rule (one-day return below 0, day's range above its 20-day average, the convention for "wide" since no number is given); inside it the position is graded by the range multiple.
- Comparison: the day's high-to-low range against the coin's average daily range of the past 20 days -> kept: today's range over the mean of today's and the prior 20 ranges is an increasing function of the exact ratio, and it is 1 exactly where that ratio is 1.
- Outcome: a rise over the next 5 days, larger the wider the day -> kept: a long position held 5 bars, sized by the range multiple.
- Verdict transfer: yes: the book is long only after wide down days in choppy calm markets, sized by width, so its 5-day gains above holding test the idea directly.
Forecast: The forecast is computed only on bars where the coin is in a choppy, calm regime (added by code), the day closed below the prior close (1-day PriceEvolution below 0), and the day's high-to-low range is above its average (MeanBarRangeRatio with short_period 1, long_period 21, "expansion" above 0). On every other bar it is 0. Inside those bars it is the range expansion (today's range over the 21-day mean range, minus 1). This value is standardised against its own past 60 values and clipped at 0, so it is long only. The forecast starts at 0 for a day just at average width and grows continuously as the day gets wider. Its size does not depend on how far the day fell.
Config: 103-02_wide-down-day-rise_1d_config.json
Side: long only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 5 bars
- Main measure: For each case (a bet of the forecast, read once per 5-bar grid cell), take the coin's return from the case's close over the next 5 bars, minus the coin's mean 5-bar return over all its windows (holding). The measure is the mean of this excess return, with its t, counting cases on the same day as one piece of evidence.
- Supporting check: Across the cases, the slope of the 5-bar excess return on the forecast's size at the case is positive ("larger the wider").
- Confirm: The mean excess 5-bar return is positive with t ≥ 2, and the slope on forecast size is above 0.
- Reject: The mean excess 5-bar return is negative with t ≤ -2.
- Inconclusive: Any t between -2 and 2, or t ≥ 2 with a slope at or below 0. A verdict needs at least 30 cases falling on at least 30 different days; fewer is inconclusive.
