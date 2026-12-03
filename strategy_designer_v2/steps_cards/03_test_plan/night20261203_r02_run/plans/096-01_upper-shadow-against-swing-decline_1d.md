---
idea: 096-01_upper-shadow-against-swing-decline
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
- Situation: in a choppy, calm market, a day's upper shadow against the coin's mean daily high-to-low range over the past 30 days -> kept
- Comparison: shadow length against the 30-day average daily range -> kept
- Outcome: the coin falls over the next 3 days, more for a longer shadow -> kept
- Verdict transfer: yes: the forecast is the shadow in 30-day mean ranges, held short for 3 days inside choppy calm, so its result is the idea's.
Forecast: The forecast uses `UpperWickComponent` with `relative_to` "mean_range", `base_period` 30 and `exclude_current` 0. That is the day's upper shadow, high minus the higher of open and close, divided by the mean daily high-to-low range of the last 30 days. It is standardised against its own past 60 values, with 20 needed before it starts, then negated. The forecast is zero when the day has no upper shadow. Otherwise it is negative (short), and it grows in size with the shadow's length against the usual range: about -10 for an average shadow, capped at -20. It never goes long. Step 3's code adds the choppy calm regime, so the book is flat outside it.
Config: 096-01_upper-shadow-against-swing-decline_1d_config.json
Side: short only (the brief): each component's forecast capped at 0 by step 3's code
Regime: choppy calm (the idea): no position outside it, by step 3's code (common/regime.md)
Criterion:
- Horizon: 3 bars
- Main measure: The cases are short signals: a fall of the forecast of at least 2 points from its last level, read once per 3-bar grid cell on choppy calm days. For each case, take the coin's 3-day return minus its normal 3-day drift, signed for the short side (this is the unusual move). Its t is computed with the cases of one day taken together.
- Supporting check: Split the cases into halves by forecast size. The mean unusual move of the larger half minus that of the smaller half must be above 0 (the decline grows with the shadow).
- Confirm: The unusual move's t is 2 or more, and the supporting check is above 0.
- Reject: The unusual move's t is -2 or less, meaning the coin rises more than its drift after long upper shadows.
- Inconclusive: Any t between -2 and 2 is inconclusive. A t of 2 or more with the check at or below 0 is also inconclusive. So is fewer than 30 distinct days with cases, across all coins and windows.
